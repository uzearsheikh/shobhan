from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('orders/', views.my_orders, name='my_orders'),
    path('review/<int:order_id>/', views.add_review, name='add_review'),
    path('payment-success/<int:order_id>/', views.payment_success, name='payment_success'),
    path('ai-studio/', views.ai_design_studio, name='ai_studio'),
]
