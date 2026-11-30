from django.contrib import admin
from my_site.models import Product, Category


# Register your models here.
admin.site.register(Product)
admin.site.register(Category)