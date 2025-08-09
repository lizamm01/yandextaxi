from django.contrib import admin
from django.urls import path
from yandex import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # dashboards
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('driver_dashboard/', views.driver_dashboard, name='driver_dashboard'),
    path('customer_dashboard/', views.customer_dashboard, name='customer_dashboard'),

    # customer actions
    path('order/create/', views.create_order, name='create_order'),

    # driver actions
    path('order/accept/<int:order_id>/', views.accept_order, name='accept_order'),
    path('order/complete/<int:order_id>/', views.complete_order, name='complete_order'),
]
