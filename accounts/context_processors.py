from .models import CartItem, Customer

def cart_status(request):
    cart_count = 0
    total_price = 0
    try:

        customer = Customer.objects.get(id=1)
        items = CartItem.objects.filter(customer=customer)

        cart_count = sum(item.quantity for item in items)
        total_price = sum(item.get_total for item in items)
    except:
        pass
    
    return {
        'cart_count': cart_count,
        'cart_total_price': total_price
    }