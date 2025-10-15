from django.urls import path
from . import views

urlpatterns = [
    path('', views.yape_view, name='home'),
    path('procesar_pago/', views.procesar_pago, name='procesar_pago'),
]