from django.contrib import admin
from billing_app.models import *
# Register your models here.


class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'product_id', 'available_stocks', 'price_per_unit','tax_percentage']
admin.site.register(Product, ProductAdmin)


class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_email', 'purchase_date']
admin.site.register(Purchase, PurchaseAdmin)


class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = ['id','purchase','product','quantity','total_price','tax_amount']
    raw_id_fields = ['product','purchase']
admin.site.register(PurchaseItem, PurchaseItemAdmin)


# class DenominationAdmin(admin.ModelAdmin):
#     list_display = ['id','value','count']
# admin.site.register(Denomination, DenominationAdmin)
