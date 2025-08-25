from django.urls import path
from . import views

app_name = 'sneat_app'

urlpatterns = [
    # Authentication
    path('', views.unified_login, name='unified_login'),
    path('login/', views.unified_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Dashboards
    path('user/dashboard/', views.user_dashboard, name='user_dashboard'),
    path('merchant/dashboard/', views.merchant_dashboard, name='merchant_dashboard'),
    path('super-admin/dashboard/', views.super_admin_dashboard, name='super_admin_dashboard'),
    
    # Merchant Management
    path('super-admin/merchants/', views.merchant_list, name='merchant_list'),
    path('super-admin/merchants/add/', views.merchant_add, name='merchant_add'),
    path('super-admin/merchants/<int:merchant_id>/edit/', views.merchant_edit, name='merchant_edit'),
    path('super-admin/merchants/<int:merchant_id>/delete/', views.merchant_delete, name='merchant_delete'),
]
