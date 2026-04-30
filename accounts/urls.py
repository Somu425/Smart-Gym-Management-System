from django.urls import path
from . import views

urlpatterns = [
    path('admin-login/', views.admin_login, name='admin_login'),
    path('member-login/', views.member_login, name='member_login'),
    path('register/', views.register_member, name='register'),
    path('logout/', views.logout_view, name='logout'),
]
