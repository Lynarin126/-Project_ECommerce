
# Create your views here.
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from .models import Product, Customer, CartItem, Customer
from django.shortcuts import redirect
from django.shortcuts import redirect, get_object_or_404

from django.http import HttpResponse
from .models import *


def home(request):
    return HttpResponse('Home_page')

def products(request):
    return HttpResponse('Products_page')

def customer(request):
    return HttpResponse('Customer_page')
def HiSPI(request):
    DTCategory = Category.objects.all()
    DTproducts = Category.objects.all()

    SPI = "Saint Paul Institute"
    UnitPrice = 5000
    Quantity = 10
    TotalPrice = UnitPrice * Quantity
    Days = ["ចន្ទ","អង្គារ","ពុធ","ព្រហស្បតិ៍","សុក្រ","សៅរ៍","អាទិត្យ",]
    Months = ["January","February","March","April","June","July","August",]
    Years = [2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010]

    DTBanner = Image.objects.get(ImageTypeID=1)
    DTSlideShow = Image.objects.filter(ImageTypeID=2)
    DTSidebarLeft = Image.objects.filter(ImageTypeID=3)
    DTSidebarRight = Image.objects.filter(ImageTypeID=4)
    DTFooter = Image.objects.filter(ImageTypeID=5)
    DTLogo = Image.objects.get(ImageTypeID=6)





    context = {
        'ObjSPI': SPI,
        'ObjTotalPrice': TotalPrice,
        'ObjDays': Days,
        'ObjMonths': Months,
        'ObjYears': Years,
        'ObjDTCategory': DTCategory,
        'ObjDTproducts': DTproducts,
        'ObjDTBanner': DTBanner,
        'ObjDTSlideShow': DTSlideShow,
        'ObjDTSidebarLeft': DTSidebarLeft,
        'ObjDTSidebarRight': DTSidebarRight,
        'ObjDTFooter': DTFooter,
        'ObjDTLogo': DTLogo,
    }


    return render(
    request,
    'accounts/index.html',
    context
)
def AboutUS(request):
    DTExclude = Image.objects.exclude(id=10)
    DTUserOrderBy = Image.objects.order_by('-id')
    DTUserFirst = Image.objects.first()
    DTUserLast = Image.objects.last()
    DTUseCount = Image.objects.count()
    DTUseExists = Image.objects.filter(id=2).exists()
    context = {
        'ObjDTExclude': DTExclude,
        'ObjDTUserOrderBy': DTUserOrderBy,
        'ObjDTUserFirst': DTUserFirst,
        'ObjDTUserLast': DTUserLast,
        'ObjDTUseCount': DTUseCount,
        'ObjDTUseExists': DTUseExists,
    }
    return render(request, 'accounts/AboutUs.html', context)


def Login(request):
    return render(request, 'accounts/Login.html')
def ContactUS(request):
    return render(request, 'accounts/ContactUS.html')
def Promotion(request):
    return render(request, 'accounts/Promotion.html')
def ProductTest(request):
    return render(request, 'accounts/Product.html')
def IndexOgani(request):
    DTProduct = Product.objects.all()
    DTCategory = Category.objects.all()
    DTBlog = Blog.objects.all()[:3]
    


    context = {
        'ObjDTProduct': DTProduct,
        'ObjDTCategory': DTCategory,
        'ObjDTBlog': DTBlog,
        
    }
    return render(request, 'Ogani/Index.html' , context)
def ShopGridOgani(request):
    DTProduct = Product.objects.all()
    DTCategory = Category.objects.all()

   
    context = {
        'ObjDTProduct': DTProduct,
        'ObjDTCategory': DTCategory,

    }

    return render(request, 'Ogani/shop-grid.html', context)
def BlogOgani(request):
    DTBlog = Blog.objects.all()[:3]
    
    context = {
        'ObjDTBlog': DTBlog,
    }
    return render(request, 'Ogani/blog.html', context)
def ContactOgani(request):
    return render(request, 'Ogani/contact.html')
def shopDetailOgani(request, ProductID):
    DTProductDetail = Product.objects.get(id=ProductID)

    DTProductDetails = ProductDetail.objects.filter(
        productID=ProductID
    ).first()  

    DTProductDetailImage = ProductDetailImage.objects.filter(
        productID=ProductID
    )

    DTRelatedProduct = Product.objects.filter(
        categoryID=DTProductDetail.categoryID
    ).exclude(id=ProductID)[:4]

    context = {
        'ObjDTProductDetail': DTProductDetail,
        'ObjDTProductDetails': DTProductDetails,
        'ObjDTProductDetailImage': DTProductDetailImage,
        'ObjDTRelatedProduct': DTRelatedProduct,
    }
    return render(request, 'Ogani/shop-details.html', context)


def shopingCartOgani(request):
    customer = Customer.objects.get(id=1)
    cart_items = CartItem.objects.filter(customer=customer)
    subtotal = sum(item.get_total for item in cart_items) 
    
    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
    }
    return render(request, 'Ogani/shoping-cart.html', context)
def blogDetailsOgani(request, BlogID):
    DTBlogDetail = Blog.objects.get(id=BlogID)
    DTBlog = Blog.objects.all().order_by('-blogDate')[:3]
    DTCategory = Category.objects.all()

    context = {
        'ObjDTBlogDetail': DTBlogDetail,
        'ObjDTBlog': DTBlog,
        'ObjDTCategory': DTCategory,
    }
    return render(request, 'Ogani/blog-details.html', context)

def checkoutOgani(request):
    customer = Customer.objects.get(id=1)
    cart_items = CartItem.objects.filter(customer=customer)
    subtotal = sum(item.get_total for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
    }
    return render(request, 'Ogani/checkout.html', context)
def shopGridByCategory(request, CategoryID):
    DTProductByCategory = Product.objects.filter(categoryID=CategoryID)
    DTCategory = Category.objects.all()
    DTProduct = Product.objects.all()
    context = {
        'ObjDTProductByCategory': DTProductByCategory,
        'ObjDTCategory': DTCategory,
        'ObjDTProduct': DTProduct,
    }
    return render(request, 'Ogani/shop-grid-by-category.html' , context)
def blog_list(request):
   
    blogs = Blog.objects.all().order_by('-blogDate')[:3]
    
    context = {
        'ObjDTBlog': blogs
    }
    return render(request, 'your_template.html', context)
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
  
    customer, created = Customer.objects.get_or_create(
        id=1, 
        defaults={'name': 'Guest User'}
    )
    
    if request.method == 'POST':
        try:
            qty = int(request.POST.get('quantity', 1))
            if qty < 1: qty = 1
        except (ValueError, TypeError):
            qty = 1
    else:
     
        qty = 1

    cart_item, created = CartItem.objects.get_or_create(
        customer=customer, 
        product=product
    )
    
    if not created:
        cart_item.quantity += qty
    else:
        cart_item.quantity = qty
        
    cart_item.save()
    
    messages.success(request, f"បានបន្ថែម {product.productName} ទៅក្នុងកន្ត្រក!")

    if request.method == 'POST':
        return redirect('shopingCartOgani')
    else:
        return redirect(request.META.get('HTTP_REFERER', 'shopingCartOgani'))
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('shopingCartOgani')
