from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('orders/', views.manage_orders, name='manage_orders'),
    path('orders/<int:order_id>/status/', views.update_order_status, name='update_order_status'),
    path('donations/', views.manage_donations, name='manage_donations'),
    path('donations/<int:donation_id>/review/', views.review_donation, name='review_donation'),
    path('creators/', views.manage_creators, name='manage_creators'),
    path('creators/<int:creator_id>/approve/', views.approve_creator, name='approve_creator'),
    path('creators/<int:creator_id>/assign/', views.assign_task, name='assign_task'),
    path('products/', views.manage_products, name='manage_products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/<int:pk>/toggle/', views.toggle_product, name='toggle_product'),
]
