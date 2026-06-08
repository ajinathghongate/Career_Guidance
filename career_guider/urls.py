from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', user_views.home_view, name='home'),
    path('users/', include('users.urls', namespace='users')),
    path('tests/', include('tests.urls', namespace='tests')),
    path('subscriptions/', include('subscriptions.urls', namespace='subscriptions')),
    path('experts/', include('experts.urls', namespace='experts')),
    path('adminpanel/', include('adminpanel.urls', namespace='adminpanel')),
    path('recommendations/', include('recommendations.urls', namespace='recommendations')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
