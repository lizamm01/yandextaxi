from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Customer, Driver, Car, Order, UzbTaxi, Payment
from django.utils import timezone

# ----------- Index (login sahifa) -----------
def index(request):
    return redirect('login')

# ----------- Login -----------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if role == 'admin' and (user.is_staff or user.is_superuser):
                return redirect('admin_dashboard')
            elif role == 'driver' and hasattr(user, 'driver'):
                return redirect('driver_dashboard')
            elif role == 'customer' and hasattr(user, 'customer'):
                return redirect('customer_dashboard')
            else:
                messages.error(request, "Siz tanlagan rolda huquqingiz yo‘q!")
        else:
            messages.error(request, "Login yoki parol xato!")
    return render(request, 'index.html')

# ----------- Logout -----------
def logout_view(request):
    logout(request)
    return redirect('login')

# ----------- Admin Dashboard -----------
@login_required
def admin_dashboard(request):
    uzb = UzbTaxi.objects.first()
    customers = Customer.objects.all()
    drivers = Driver.objects.all()
    return render(request, 'admin_dashboard.html', {
        'uzb': uzb, 'customers': customers, 'drivers': drivers
    })

# ----------- Driver Dashboard -----------
@login_required
def driver_dashboard(request):
    orders = Order.objects.filter(status__in=['new','pending'])
    current_orders = Order.objects.filter(driver__user=request.user)
    return render(request, 'driver_dashboard.html', {
        'orders': orders,
        'current_orders': current_orders
    })

# ----------- Customer Dashboard -----------
@login_required
def customer_dashboard(request):
    customer = request.user.customer
    orders = Order.objects.filter(customer=customer)
    return render(request, 'customer_dashboard.html', {'orders': orders})

# ----------- Order yaratish -----------
@login_required
def create_order(request):
    customer = request.user.customer
    if request.method == 'POST':
        start_point = request.POST['start_point']
        finish_point = request.POST['finish_point']
        distance = float(request.POST['distance'])
        price = distance * 5000
        Order.objects.create(
            customer=customer,
            start_point=start_point,
            finish_point=finish_point,
            distance=distance,
            price=price,
            status='new',
            created_at=timezone.now()
        )
        messages.success(request, "Buyurtma yaratildi!")
        return redirect('customer_dashboard')
    return render(request, 'create_order.html')

# ----------- Driver: Buyurtma qabul qilish -----------
@login_required
def accept_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    driver = request.user.driver
    if order.status in ['new','pending']:
        order.driver = driver
        order.status = 'on_the_way'
        order.save()
        messages.success(request, 'Buyurtma qabul qilindi!')
    return redirect('driver_dashboard')

# ----------- Driver: Buyurtma tugatish -----------
@login_required
def complete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    driver = request.user.driver
    if order.driver == driver and order.status == 'on_the_way':
        order.status = 'completed'
        order.save()
        uzb = UzbTaxi.objects.first() or UzbTaxi.objects.create(title='UzbTaxi', balance=0)
        Payment.objects.create(
            order=order, customer=order.customer, driver=order.driver,
            amount=order.price, paid_to_company=True
        )
        uzb.balance += order.price
        uzb.save()
        messages.success(request, 'Buyurtma tugadi va pul balansga tushdi.')
    return redirect('driver_dashboard')
