from django.shortcuts import render
from django.views import View
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib.auth import REDIRECT_FIELD_NAME
from recipes.models import Recipe
from orders.models import Order
from .forms import LoginForm
from django.core.cache import cache
from django.http import HttpResponseForbidden
import logging

logger = logging.getLogger(__name__)
file_handler = logging.FileHandler("blocked_ips.log")
formatter = logging.Formatter("%(asctime)s - %(message)s")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.INFO)


# Create your views here.
class Home(LoginRequiredMixin, View):
    def get(self, request):
        orders = Order.objects.all().order_by("-created_at")
        # categories = Category.objects.all()
        recipes = Recipe.objects.all()
        return render(
            request, "home.html", {"orders": orders, "latest_recipes": recipes}
        )


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    form_class = LoginForm

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0]
        else:
            ip = request.META.get("REMOTE_ADDR")
        return ip

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            redirect_to = self.request.GET.get(REDIRECT_FIELD_NAME, reverse("home"))
            return redirect(redirect_to)

        ip = self.get_client_ip(request)
        if cache.get(f"blocked_{ip}"):
            return HttpResponseForbidden(
                "Too many login attempts. Please try again later."
            )

        return super().dispatch(request, *args, **kwargs)

    def form_invalid(self, form):
        ip = self.get_client_ip(self.request)
        attempts = cache.get(f"login_attempts_{ip}", 0) + 1
        cache.set(f"login_attempts_{ip}", attempts, 60 * 15)  # 15 minutes timeout

        if attempts > 3:
            cache.set(f"blocked_{ip}", True, 60 * 15)  # Block for 15 minutes
            logger.info(f"Blocked IP: {ip}")

        return super().form_invalid(form)

    def form_valid(self, form):
        ip = self.get_client_ip(self.request)
        cache.delete(f"login_attempts_{ip}")
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.GET.get(REDIRECT_FIELD_NAME)
        if next_url:
            return next_url
        return reverse("home")


class CustomLogoutView(View):
    def get(self, request):
        if request.user.is_authenticated:
            logout(request)
        return redirect("login")

    def post(self, request):
        logout(request)
        return redirect("login")
