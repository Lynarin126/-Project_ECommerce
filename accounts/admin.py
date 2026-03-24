from django.contrib import admin
from .models import Customer, Category, Image, ImageType, Product, ProductDetail, ProductDetailImage, Blog
from django.utils.html import format_html
# Register your models here.
admin.site.site_header = "Saint Paul Institute"
admin.site.site_title = "Saint Paul Institute Admin Panel"
admin.site.index_title = "SPI Admin Panel"

admin.site.register(Customer)
admin.site.register(Category)

# class ProductAdmin(admin.ModelAdmin):

#     def image_preview(self, obj):
#         if obj.productImage:
#             return format_html('<img src="/static{}" style="width: 100px; height: auto;" />', obj.productImage.url)
#         return "No Image"

#     image_preview.short_description = 'Image Preview'

#     list_display = ["image_preview","productName","categoryID","price", "quantity","productDate"]
#     list_filter = ["productDate"]
#     search_fields = ["productName"]
#     date_hierarchy = "productDate"
#     list_per_page = 1
#     readonly_fields = ["image_preview"]

# admin.site.register(Products , ProductAdmin)

admin.site.register(Image)
admin.site.register(ImageType)

admin.site.register(Product)
admin.site.register(ProductDetail)
admin.site.register(ProductDetailImage)
admin.site.register(Blog)