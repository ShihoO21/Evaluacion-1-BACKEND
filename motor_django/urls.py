from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from transporte import views


urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.bienvenida, name='bienvenida'),

    path('login/', LoginView.as_view(
        template_name='crud/login.html'
    ), name='login'),

    path('logout/', LogoutView.as_view(),
         name='logout'),

    path('transporte/', include('transporte.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

]
