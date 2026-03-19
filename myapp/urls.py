from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('partner-a/', views.partner_a, name='partner_a'),

    path('partner-b/', views.partner_b, name='partner_b'),

]