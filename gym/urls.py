from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    
    # Admin routes
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.member_create, name='member_create'),
    path('members/<int:pk>/edit/', views.member_edit, name='member_edit'),
    path('members/<int:pk>/delete/', views.member_delete, name='member_delete'),
    
    path('plans/', views.plan_list, name='plan_list'),
    path('plans/add/', views.plan_create, name='plan_create'),
    path('plans/<int:pk>/edit/', views.plan_edit, name='plan_edit'),
    path('plans/<int:pk>/delete/', views.plan_delete, name='plan_delete'),

    path('payments/', views.admin_payment_list, name='admin_payment_list'),
    path('payments/add/', views.admin_payment_create, name='admin_payment_create'),
    path('payments/<int:pk>/edit/', views.admin_payment_edit, name='admin_payment_edit'),
    path('payments/<int:pk>/delete/', views.admin_payment_delete, name='admin_payment_delete'),
    path('payments/<int:pk>/status/', views.admin_payment_status, name='admin_payment_status'),
    
    path('attendance/', views.admin_attendance_list, name='admin_attendance_list'),
    path('attendance/add/', views.admin_attendance_create, name='admin_attendance_create'),
    path('attendance/<int:pk>/edit/', views.admin_attendance_edit, name='admin_attendance_edit'),
    path('attendance/<int:pk>/delete/', views.admin_attendance_delete, name='admin_attendance_delete'),
    
    path('trainers/', views.admin_trainer_list, name='admin_trainer_list'),
    path('trainers/add/', views.admin_trainer_create, name='admin_trainer_create'),
    path('trainers/<int:pk>/edit/', views.admin_trainer_edit, name='admin_trainer_edit'),
    path('trainers/<int:pk>/delete/', views.admin_trainer_delete, name='admin_trainer_delete'),

    path('equipment/', views.admin_equipment_list, name='admin_equipment_list'),
    path('equipment/add/', views.admin_equipment_create, name='admin_equipment_create'),
    path('equipment/<int:pk>/edit/', views.admin_equipment_edit, name='admin_equipment_edit'),
    path('equipment/<int:pk>/delete/', views.admin_equipment_delete, name='admin_equipment_delete'),

    # Member routes
    path('member-dashboard/', views.member_dashboard, name='member_dashboard'),
    path('my-profile/', views.member_profile_update, name='member_profile_update'),
    path('my-payments/', views.member_payments, name='member_payments'),
    path('my-payments/<int:pk>/checkout/', views.member_checkout, name='member_checkout'),
    path('my-payments/<int:pk>/process/', views.member_process_payment, name='member_process_payment'),
    path('my-attendance/', views.member_attendance, name='member_attendance'),
    
    # New Admin Routes
    path('workouts/', views.admin_workout_list, name='admin_workout_list'),
    path('workouts/add/', views.admin_workout_create, name='admin_workout_create'),
    path('workouts/<int:pk>/edit/', views.admin_workout_edit, name='admin_workout_edit'),
    path('workouts/<int:pk>/delete/', views.admin_workout_delete, name='admin_workout_delete'),

    path('diets/', views.admin_diet_list, name='admin_diet_list'),
    path('diets/add/', views.admin_diet_create, name='admin_diet_create'),
    path('diets/<int:pk>/edit/', views.admin_diet_edit, name='admin_diet_edit'),
    path('diets/<int:pk>/delete/', views.admin_diet_delete, name='admin_diet_delete'),

    path('notifications/', views.admin_notification_list, name='admin_notification_list'),
    path('notifications/add/', views.admin_notification_create, name='admin_notification_create'),

    path('reports/', views.admin_reports, name='admin_reports'),

    # New Member Routes
    path('my-workouts/', views.member_workouts, name='member_workouts'),
    path('my-diets/', views.member_diets, name='member_diets'),
    path('my-notifications/', views.member_notifications, name='member_notifications'),
    
    # Shared Route
    path('payments/<int:pk>/receipt/', views.payment_receipt, name='payment_receipt'),
]
