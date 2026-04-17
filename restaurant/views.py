from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.conf import settings
from .models import  Order
from core.models import Food
import json


def home(request):
    """Home page view"""
    featured_foods = Food.objects.filter(is_available=True)[:6]
    context = {
        'featured_foods': featured_foods,
    }
    return render(request, 'restaurant/home.html', context)


def menu(request):
    """Menu page view"""
    foods = Food.objects.filter(is_available=True)
    context = {
        'foods': foods,
    }
    return render(request, 'restaurant/menu.html', context)


def food_detail(request, food_id):
    """Food detail and order page"""
    food = get_object_or_404(Food, id=food_id, is_available=True)
    context = {
        'food': food,
    }
    return render(request, 'restaurant/order.html', context)


@require_http_methods(['POST'])
def submit_order(request, food_id):
    """Handle order submission"""
    try:
        food = get_object_or_404(Food, id=food_id, is_available=True)
        
        # Get form data
        customer_name = request.POST.get('customer_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        address = request.POST.get('address', '').strip()
        quantity = int(request.POST.get('quantity', 1))
        note = request.POST.get('note', '').strip()
        
        # Validation
        if not all([customer_name, phone, email, address]):
            return JsonResponse({'success': False, 'message': 'Please fill all required fields'})
        
        if quantity < 1:
            return JsonResponse({'success': False, 'message': 'Quantity must be at least 1'})
        
        # Create order
        order = Order.objects.create(
            customer_name=customer_name,
            phone=phone,
            email=email,
            address=address,
            food=food,
            quantity=quantity,
            note=note
        )
        
        # Send email notification
        send_order_email(order)
        
        return JsonResponse({
            'success': True,
            'message': 'Order placed successfully! We will contact you soon.',
            'order_id': order.id
        })
    
    except ValueError:
        return JsonResponse({'success': False, 'message': 'Invalid quantity'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'Error: {str(e)}'})


def send_order_email(order):
    """Send email notification for new order"""
    subject = f'New Order #{order.id} - {order.food.name}'
    message = f"""
    New Order Received!
    
    Order ID: {order.id}
    Customer Name: {order.customer_name}
    Phone: {order.phone}
    Email: {order.email}
    Address: {order.address}
    
    Food Item: {order.food.name}
    Quantity: {order.quantity}
    Price per Item: ${order.food.price}
    Total Price: ${order.total_price}
    
    Special Note: {order.note if order.note else 'None'}
    
    Order Time: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}
    """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )
    except Exception as e:
        print(f'Error sending email: {str(e)}')


def about(request):
    """About page view"""
    return render(request, 'restaurant/about.html')


def contact(request):
    """Contact page view"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message_text = request.POST.get('message', '').strip()
        
        if not all([name, email, message_text]):
            return JsonResponse({'success': False, 'message': 'Please fill all fields'})
        
        # Send contact email
        subject = f'Contact Form Submission from {name}'
        message = f"""
        Name: {name}
        Email: {email}
        
        Message:
        {message_text}
        """
        
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL],
                fail_silently=False,
            )
            return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': f'Error: {str(e)}'})
    
    return render(request, 'restaurant/contact.html')
