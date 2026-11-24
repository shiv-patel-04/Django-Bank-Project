from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path("logout/", views.logout, name="logout"),
    path('create_account/', views.create_account, name='create_account'),
    path('account_success/', views.account_success, name='account_success'),
    path("dashboard/", views.dashboard, name="dashboard"),
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('balance/', views.balance, name='balance'),
    path('show_accounts/', views.show_accounts, name='show_accounts'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]