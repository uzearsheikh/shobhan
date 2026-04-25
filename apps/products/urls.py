from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('sell/', views.sell_clothes, name='sell_clothes'),
    path('buy/<int:pk>/', views.purchase_product, name='purchase_product'),
]
