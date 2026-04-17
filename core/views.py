from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import Food, Table, Order, OrderItem
from django.conf import settings
from django.core.mail import send_mail
from decimal import Decimal

def scan_qr(request, table_id):
    table = get_object_or_404(Table, id=table_id, is_active=True)
    
    # Set session data
    request.session['table_id'] = table.id
    request.session['session_start'] = timezone.now().isoformat()
    request.session.set_expiry(900)  # 15 minutes
    
    return redirect('core:order_page')

def order_page(request):
    table_id = request.session.get('table_id')
    session_start = request.session.get('session_start')
    
    if not table_id or not session_start:
        return render(request, 'core/error.html', {'message': 'Session expired or invalid. Please scan the QR code again.'})
    
    # Check if session is older than 15 minutes (redundant but safe)
    start_time = timezone.datetime.fromisoformat(session_start)
    if (timezone.now() - start_time).total_seconds() > 900:
        request.session.flush()
        return render(request, 'core/error.html', {'message': 'Session expired. Please scan the QR code again.'})
    
    table = get_object_or_404(Table, id=table_id)
    foods = Food.objects.filter(is_available=True)
    
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        phone = request.POST.get('phone')
        special_note = request.POST.get('special_note')
        
        # Create Order
        order = Order.objects.create(
            table=table,
            customer_name=customer_name,
            phone=phone,
            special_note=special_note,
            total_price=0
        )
        
        total_price = Decimal('0.00')
        items_added = False
        
        for food in foods:
            quantity = request.POST.get(f'quantity_{food.id}')
            if quantity and int(quantity) > 0:
                qty = int(quantity)
                price = food.price * qty
                OrderItem.objects.create(
                    order=order,
                    food=food,
                    quantity=qty,
                    price=food.price
                )
                total_price += price
                items_added = True
        
        if not items_added:
            order.delete()
            messages.error(request, "Please select at least one item.")
            return redirect('core:order_page')
            
        order.total_price = total_price
        order.save()
        
        # Clear session after order
        request.session.flush()
        
        # Send Email Notification
        try:
            send_order_email(order)
        except Exception as e:
            print(f"Email failed: {e}")
            
        return render(request, 'core/success.html', {'order': order})
        
    return render(request, 'core/order.html', {'table': table, 'foods': foods})

def send_order_email(order):
    # Only send if configured
    if not hasattr(settings, 'ADMIN_EMAIL') or not settings.ADMIN_EMAIL:
        return

    subject = f"New Order #{order.id} - Table {order.table.table_number}"
    items = order.items.all()
    item_list = "\n".join([f"- {item.food.name} x {item.quantity} (${item.price * item.quantity})" for item in items])
    message = f"New order received!\n\nTable: {order.table.table_number}\nCustomer: {order.customer_name or 'N/A'}\nItems:\n{item_list}\n\nTotal: ${order.total_price}\nNote: {order.special_note or 'None'}"
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [settings.ADMIN_EMAIL],
        fail_silently=True,
    )
