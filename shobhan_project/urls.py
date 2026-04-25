from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

def home_redirect(request):
    return redirect('login')

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', home_redirect),
    path('auth/', include('apps.accounts.urls')),
    path('customer/', include('apps.orders.urls')),
    path('products/', include('apps.products.urls')),
    path('creator/', include('apps.creators.urls')),
    path('admin-panel/', include('apps.credits.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
