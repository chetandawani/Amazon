from django.contrib import admin

# Register your models here.
from ecommerceap.models import Contact,Product,OrderUpdate,Order
admin.site.register(Contact)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(OrderUpdate)