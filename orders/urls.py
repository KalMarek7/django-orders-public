from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("", views.OrderListView.as_view(), name="list"),
    path("<int:pk>/", views.OrderDetailView.as_view(), name="order-detail"),
    path("create/", views.OrderCreateView.as_view(), name="order-create"),
    path("<int:pk>/update/", views.OrderUpdateView.as_view(), name="order-update"),
    path("<int:pk>/delete/", views.OrderDeleteView.as_view(), name="order-delete"),
    path("api/scan-receipt/", views.receipt_scan_api, name="receipt_scan_api"),
    path(
        "api/scan-receipt/<int:pk>", views.receipt_scan_api, name="receipt_scan_api_pk"
    ),
]
