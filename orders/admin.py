from django.contrib import admin
from .models import Order, OrderItem, OrderImage

class OrderImageInline(admin.TabularInline):
    model = OrderImage
    extra = 1

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderImageInline]

admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem)