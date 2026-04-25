from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.creator_dashboard, name='creator_dashboard'),
    path('upload/', views.upload_product, name='upload_product'),
    path('task/<int:task_id>/submit/', views.submit_task, name='submit_task'),
    path('become/', views.become_creator, name='become_creator'),
]
