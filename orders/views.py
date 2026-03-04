import json
from collections import defaultdict

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.forms import inlineformset_factory
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .forms import OrderForm, OrderImageFormSet, OrderItemForm
from .models import Order, OrderItem
from .services import get_items_from_receipt


class OrderListView(LoginRequiredMixin, generic.ListView):
    model = Order
    template_name = "orders/order_list.html"
    context_object_name = "orders"
    paginate_by = 10

    def get_queryset(self):
        return Order.objects.all().order_by("-created_at")


class OrderDetailView(LoginRequiredMixin, generic.DetailView):
    model = Order
    template_name = "orders/order_detail.html"
    context_object_name = "order"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class OrderCreateView(LoginRequiredMixin, generic.CreateView):
    model = Order
    template_name = "orders/order_form.html"
    form_class = OrderForm
    success_url = reverse_lazy("orders:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context["image_formset"] = OrderImageFormSet(
                self.request.POST, self.request.FILES
            )
        else:
            context["image_formset"] = OrderImageFormSet()
        return context

    def form_valid(self, form):
        self.object = form.save(commit=False)
        context = self.get_context_data()
        image_formset = context["image_formset"]

        if self.object:  # for pylance
            if not self.object.recipe:
                messages.error(self.request, "Invalid order data: Recipe not found.")
                return self.form_invalid(form)

            if form.is_valid() and image_formset.is_valid():
                self.object.save()
                image_formset.instance = self.object
                image_formset.save()

                recipe = self.object.recipe

                total_cost = sum(
                    recipe_ingredient.price
                    for recipe_ingredient in recipe.recipeingredient_set.all()
                )
                self.object.total_cost = total_cost
                self.object.save()

                for recipe_ingredient in recipe.recipeingredient_set.all():
                    OrderItem.objects.create(
                        order=self.object,
                        ingredient=recipe_ingredient.ingredient,
                        quantity=recipe_ingredient.quantity,
                        unit=recipe_ingredient.unit,
                        price=recipe_ingredient.price,
                    )
                messages.success(self.request, "Order created successfully.")
                return redirect(
                    reverse_lazy("orders:order-update", kwargs={"pk": self.object.pk})
                )
            else:
                return self.form_invalid(form)


class OrderUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Order
    template_name = "orders/order_form.html"
    form_class = OrderForm
    # success_url = reverse_lazy("orders:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # print(context)
        OrderItemFormSet = inlineformset_factory(
            Order, OrderItem, form=OrderItemForm, extra=1, can_delete=True
        )
        if self.request.POST:
            context["formset"] = OrderItemFormSet(
                self.request.POST, instance=self.object
            )
            context["image_formset"] = OrderImageFormSet(
                self.request.POST, self.request.FILES, instance=self.object
            )
        else:
            context["formset"] = OrderItemFormSet(instance=self.object)
            context["image_formset"] = OrderImageFormSet(instance=self.object)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()

        OrderItemFormSet = inlineformset_factory(
            Order, OrderItem, form=OrderItemForm, extra=1, can_delete=True
        )
        formset = OrderItemFormSet(request.POST, request.FILES, instance=self.object)
        image_formset = OrderImageFormSet(
            request.POST, request.FILES, instance=self.object
        )

        if form.is_valid() and formset.is_valid() and image_formset.is_valid():
            self.object = form.save()
            formset.save()
            image_formset.save()

            # Recalculate total price based on all items associated with the order
            total_cost = sum(
                item.price for item in self.object.items.all() if item.price is not None
            )
            self.object.total_cost = total_cost
            self.object.save()

            messages.success(request, "Order updated successfully.")
            return redirect(
                reverse_lazy("orders:order-detail", kwargs={"pk": self.object.pk})
            )
        else:
            # Print formset errors for debugging
            print("Orders formset errors:", formset.errors)
            print("Image formset errors:", image_formset.errors)
            return self.render_to_response(
                self.get_context_data(
                    form=form, formset=formset, image_formset=image_formset
                )
            )


class OrderDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Order
    template_name = "orders/order_confirm_delete.html"
    success_url = reverse_lazy("orders:list")


@csrf_exempt
@require_POST
def receipt_scan_api(request, pk=None):
    if not request.FILES.get("receipt_image"):
        return HttpResponseBadRequest(json.dumps({"error": "No image provided."}))
    image_file = request.FILES["receipt_image"]
    image_bytes = image_file.read()

    try:
        aggregated = defaultdict(
            lambda: {
                "quantity": 0,
                "total_price": 0,
                "unit": "SZT",
                "unit_price": 0,
            }
        )
        items = get_items_from_receipt(image_bytes)

        for item in items:
            name = item["name"]
            aggregated[name]["quantity"] += item["quantity"]
            aggregated[name]["total_price"] += item["total_price"]
            aggregated[name]["unit_price"] = item["unit_price"]

        result = [{"name": name, **data} for name, data in aggregated.items()]
        print(f"RESULT: {result}")
        return JsonResponse({"items": result})
    except Exception as e:
        print(e)
        return JsonResponse({"error": "Failed to process receipt."}, status=500)
