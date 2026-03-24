from django.urls import path
from . import views
urlpatterns = [
    path('home/', views.home),
    path('products/', views.products),
    path('customer/', views.customer),
    path('HiSPI/', views.HiSPI),
    path('AboutUS/', views.AboutUS, name='AboutUS'),
    path('Login/', views.Login, name='Login'),
    path('ContactUS/', views.ContactUS, name='ContactUS'),
    path('Promotion/', views.Promotion, name='Promotion'),
    path('Product/', views.ProductTest, name='Product'),


    path('', views.IndexOgani, name='IndexOgani'),
    path('ShopGridOgani/', views.ShopGridOgani, name='ShopGridOgani'),
    path('BlogOgani/', views.BlogOgani, name='BlogOgani'),
    path('ContactOgani/', views.ContactOgani, name='ContactOgani'),
    path('shopDetailOgani/<int:ProductID>/', views.shopDetailOgani, name='shopDetailOgani'),
    path('shopingCartOgani/', views.shopingCartOgani, name='shopingCartOgani'),
    path('checkoutOgani/', views.checkoutOgani, name='checkoutOgani'),
    path('shopGridByCategory/<int:CategoryID>/', views.shopGridByCategory, name='shopGridByCategory'),
    path('blogDetailsOgani/<int:BlogID>/',views.blogDetailsOgani,name='blogDetailsOgani'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkoutOgani, name='checkoutOgani'),
    


]