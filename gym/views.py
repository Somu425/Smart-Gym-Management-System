from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Member, MembershipPlan, Payment, Attendance, Trainer, Equipment, WorkoutPlan, DietPlan, Notification
from accounts.models import CustomUser
from datetime import date
from django.db.models import Sum, Count

def is_admin(user):
    return user.is_authenticated and (user.is_admin or user.is_superuser)

def is_member(user):
    return user.is_authenticated and user.is_member

def home_view(request):
    plans = MembershipPlan.objects.all()
    return render(request, 'gym/home.html', {'plans': plans})

# ================== ADMIN VIEWS ==================
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_members = Member.objects.count()
    active_members = Member.objects.filter(plan__isnull=False).count()
    today_registrations = Member.objects.filter(join_date=date.today()).count()
    pending_payments = Payment.objects.filter(status='Pending').count()
    
    context = {
        'total_members': total_members,
        'active_members': active_members,
        'today_registrations': today_registrations,
        'pending_payments': pending_payments,
    }
    return render(request, 'gym/admin_dashboard.html', context)

@user_passes_test(is_admin)
def member_list(request):
    members = Member.objects.all()
    return render(request, 'gym/member_list.html', {'members': members})

@user_passes_test(is_admin)
def member_create(request):
    if request.method == 'POST':
        u_name = request.POST.get('username')
        p_word = request.POST.get('password')
        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        plan_id = request.POST.get('plan')
        
        user = CustomUser.objects.create_user(username=u_name, password=p_word, first_name=f_name, last_name=l_name, is_member=True)
        plan = MembershipPlan.objects.get(id=plan_id) if plan_id else None
        Member.objects.create(user=user, phone=phone, address=address, plan=plan)
        messages.success(request, 'Member created successfully.')
        return redirect('member_list')
        
    plans = MembershipPlan.objects.all()
    return render(request, 'gym/member_form.html', {'plans': plans})

@user_passes_test(is_admin)
def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.user.first_name = request.POST.get('first_name')
        member.user.last_name = request.POST.get('last_name')
        member.user.save()
        
        member.phone = request.POST.get('phone')
        member.address = request.POST.get('address')
        plan_id = request.POST.get('plan')
        member.plan = MembershipPlan.objects.get(id=plan_id) if plan_id else None
        member.save()
        messages.success(request, 'Member updated successfully.')
        return redirect('member_list')
        
    plans = MembershipPlan.objects.all()
    return render(request, 'gym/member_form.html', {'member': member, 'plans': plans})

@user_passes_test(is_admin)
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.user.delete() # Deletes member due to CASCADE
        messages.success(request, 'Member deleted successfully.')
        return redirect('member_list')
    return render(request, 'gym/confirm_delete.html', {'obj': member})

@user_passes_test(is_admin)
def plan_list(request):
    plans = MembershipPlan.objects.all()
    return render(request, 'gym/plan_list.html', {'plans': plans})

@user_passes_test(is_admin)
def plan_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        duration = request.POST.get('duration_days')
        MembershipPlan.objects.create(name=name, price=price, duration_days=duration)
        messages.success(request, 'Plan created successfully.')
        return redirect('plan_list')
    return render(request, 'gym/plan_form.html')

@user_passes_test(is_admin)
def plan_edit(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    if request.method == 'POST':
        plan.name = request.POST.get('name')
        plan.price = request.POST.get('price')
        plan.duration_days = request.POST.get('duration_days')
        plan.save()
        messages.success(request, 'Plan updated successfully.')
        return redirect('plan_list')
    return render(request, 'gym/plan_form.html', {'plan': plan})

@user_passes_test(is_admin)
def plan_delete(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    if request.method == 'POST':
        plan.delete()
        messages.success(request, 'Plan deleted successfully.')
        return redirect('plan_list')
    return render(request, 'gym/confirm_delete.html', {'obj': plan})

@user_passes_test(is_admin)
def admin_payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'gym/payment_list.html', {'payments': payments})

@user_passes_test(is_admin)
def admin_payment_status(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.status = request.POST.get('status')
        payment.save()
        messages.success(request, 'Payment status updated.')
    return redirect('admin_payment_list')

@user_passes_test(is_admin)
def admin_payment_create(request):
    if request.method == 'POST':
        member_id = request.POST.get('member')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        status = request.POST.get('status')
        member = get_object_or_404(Member, id=member_id)
        Payment.objects.create(member=member, amount=amount, date=date, status=status)
        messages.success(request, 'Payment manually created.')
        return redirect('admin_payment_list')
    members = Member.objects.all()
    return render(request, 'gym/payment_form.html', {'members': members})

@user_passes_test(is_admin)
def admin_payment_edit(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        member_id = request.POST.get('member')
        payment.member = get_object_or_404(Member, id=member_id)
        payment.amount = request.POST.get('amount')
        payment.date = request.POST.get('date')
        payment.status = request.POST.get('status')
        payment.save()
        messages.success(request, 'Payment updated.')
        return redirect('admin_payment_list')
    members = Member.objects.all()
    return render(request, 'gym/payment_form.html', {'payment': payment, 'members': members})

@user_passes_test(is_admin)
def admin_payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment deleted.')
        return redirect('admin_payment_list')
    return render(request, 'gym/confirm_delete.html', {'obj': f"Payment of ₹{payment.amount} by {payment.member}"})

@user_passes_test(is_admin)
def admin_attendance_list(request):
    records = Attendance.objects.all().order_by('-date', '-time_in')
    return render(request, 'gym/attendance_list.html', {'records': records})

@user_passes_test(is_admin)
def admin_attendance_create(request):
    if request.method == 'POST':
        member_id = request.POST.get('member')
        date = request.POST.get('date')
        time_in = request.POST.get('time_in')
        member = get_object_or_404(Member, id=member_id)
        Attendance.objects.create(member=member, date=date, time_in=time_in)
        messages.success(request, 'Attendance logged manually.')
        return redirect('admin_attendance_list')
    members = Member.objects.all()
    return render(request, 'gym/attendance_form.html', {'members': members})

@user_passes_test(is_admin)
def admin_attendance_edit(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        member_id = request.POST.get('member')
        record.member = get_object_or_404(Member, id=member_id)
        record.date = request.POST.get('date')
        record.time_in = request.POST.get('time_in')
        record.save()
        messages.success(request, 'Attendance record updated.')
        return redirect('admin_attendance_list')
    members = Member.objects.all()
    return render(request, 'gym/attendance_form.html', {'record': record, 'members': members})

@user_passes_test(is_admin)
def admin_attendance_delete(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Attendance record deleted.')
        return redirect('admin_attendance_list')
    return render(request, 'gym/confirm_delete.html', {'obj': f"Attendance on {record.date} for {record.member}"})

@user_passes_test(is_admin)
def admin_trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'gym/trainer_list.html', {'trainers': trainers})

@user_passes_test(is_admin)
def admin_trainer_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        specialty = request.POST.get('specialty')
        phone = request.POST.get('phone')
        Trainer.objects.create(name=name, specialty=specialty, phone=phone)
        messages.success(request, 'Trainer added successfully.')
        return redirect('admin_trainer_list')
    return render(request, 'gym/trainer_form.html')

@user_passes_test(is_admin)
def admin_trainer_edit(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    if request.method == 'POST':
        trainer.name = request.POST.get('name')
        trainer.specialty = request.POST.get('specialty')
        trainer.phone = request.POST.get('phone')
        trainer.save()
        messages.success(request, 'Trainer updated successfully.')
        return redirect('admin_trainer_list')
    return render(request, 'gym/trainer_form.html', {'trainer': trainer})

@user_passes_test(is_admin)
def admin_trainer_delete(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    if request.method == 'POST':
        trainer.delete()
        messages.success(request, 'Trainer deleted successfully.')
        return redirect('admin_trainer_list')
    return render(request, 'gym/confirm_delete.html', {'obj': trainer})

@user_passes_test(is_admin)
def admin_equipment_list(request):
    equipment = Equipment.objects.all()
    return render(request, 'gym/equipment_list.html', {'equipment': equipment})

@user_passes_test(is_admin)
def admin_equipment_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        quantity = request.POST.get('quantity')
        condition = request.POST.get('condition')
        Equipment.objects.create(name=name, quantity=quantity, condition=condition)
        messages.success(request, 'Equipment added successfully.')
        return redirect('admin_equipment_list')
    return render(request, 'gym/equipment_form.html')

@user_passes_test(is_admin)
def admin_equipment_edit(request, pk):
    eq = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        eq.name = request.POST.get('name')
        eq.quantity = request.POST.get('quantity')
        eq.condition = request.POST.get('condition')
        eq.save()
        messages.success(request, 'Equipment updated successfully.')
        return redirect('admin_equipment_list')
    return render(request, 'gym/equipment_form.html', {'equipment': eq})

@user_passes_test(is_admin)
def admin_equipment_delete(request, pk):
    eq = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        eq.delete()
        messages.success(request, 'Equipment deleted successfully.')
        return redirect('admin_equipment_list')
    return render(request, 'gym/confirm_delete.html', {'obj': eq})

# ================== ADMIN: WORKOUT PLANS ==================
@user_passes_test(is_admin)
def admin_workout_list(request):
    workouts = WorkoutPlan.objects.all().order_by('-date_assigned')
    return render(request, 'gym/workout_list.html', {'workouts': workouts})

@user_passes_test(is_admin)
def admin_workout_create(request):
    if request.method == 'POST':
        member_id = request.POST.get('member')
        trainer_id = request.POST.get('trainer')
        name = request.POST.get('name')
        description = request.POST.get('description')
        member = get_object_or_404(Member, id=member_id)
        trainer = get_object_or_404(Trainer, id=trainer_id) if trainer_id else None
        WorkoutPlan.objects.create(member=member, trainer=trainer, name=name, description=description)
        messages.success(request, 'Workout plan assigned successfully.')
        return redirect('admin_workout_list')
    members = Member.objects.all()
    trainers = Trainer.objects.all()
    return render(request, 'gym/workout_form.html', {'members': members, 'trainers': trainers})

@user_passes_test(is_admin)
def admin_workout_edit(request, pk):
    workout = get_object_or_404(WorkoutPlan, pk=pk)
    if request.method == 'POST':
        member_id = request.POST.get('member')
        trainer_id = request.POST.get('trainer')
        workout.member = get_object_or_404(Member, id=member_id)
        workout.trainer = get_object_or_404(Trainer, id=trainer_id) if trainer_id else None
        workout.name = request.POST.get('name')
        workout.description = request.POST.get('description')
        workout.save()
        messages.success(request, 'Workout plan updated successfully.')
        return redirect('admin_workout_list')
    members = Member.objects.all()
    trainers = Trainer.objects.all()
    return render(request, 'gym/workout_form.html', {'workout': workout, 'members': members, 'trainers': trainers})

@user_passes_test(is_admin)
def admin_workout_delete(request, pk):
    workout = get_object_or_404(WorkoutPlan, pk=pk)
    if request.method == 'POST':
        workout.delete()
        messages.success(request, 'Workout plan deleted successfully.')
        return redirect('admin_workout_list')
    return render(request, 'gym/confirm_delete.html', {'obj': workout})

# ================== ADMIN: DIET PLANS ==================
@user_passes_test(is_admin)
def admin_diet_list(request):
    diets = DietPlan.objects.all().order_by('-date_assigned')
    return render(request, 'gym/diet_list.html', {'diets': diets})

@user_passes_test(is_admin)
def admin_diet_create(request):
    if request.method == 'POST':
        member_id = request.POST.get('member')
        trainer_id = request.POST.get('trainer')
        name = request.POST.get('name')
        description = request.POST.get('description')
        member = get_object_or_404(Member, id=member_id)
        trainer = get_object_or_404(Trainer, id=trainer_id) if trainer_id else None
        DietPlan.objects.create(member=member, trainer=trainer, name=name, description=description)
        messages.success(request, 'Diet plan assigned successfully.')
        return redirect('admin_diet_list')
    members = Member.objects.all()
    trainers = Trainer.objects.all()
    return render(request, 'gym/diet_form.html', {'members': members, 'trainers': trainers})

@user_passes_test(is_admin)
def admin_diet_edit(request, pk):
    diet = get_object_or_404(DietPlan, pk=pk)
    if request.method == 'POST':
        member_id = request.POST.get('member')
        trainer_id = request.POST.get('trainer')
        diet.member = get_object_or_404(Member, id=member_id)
        diet.trainer = get_object_or_404(Trainer, id=trainer_id) if trainer_id else None
        diet.name = request.POST.get('name')
        diet.description = request.POST.get('description')
        diet.save()
        messages.success(request, 'Diet plan updated successfully.')
        return redirect('admin_diet_list')
    members = Member.objects.all()
    trainers = Trainer.objects.all()
    return render(request, 'gym/diet_form.html', {'diet': diet, 'members': members, 'trainers': trainers})

@user_passes_test(is_admin)
def admin_diet_delete(request, pk):
    diet = get_object_or_404(DietPlan, pk=pk)
    if request.method == 'POST':
        diet.delete()
        messages.success(request, 'Diet plan deleted successfully.')
        return redirect('admin_diet_list')
    return render(request, 'gym/confirm_delete.html', {'obj': diet})

# ================== ADMIN: NOTIFICATIONS ==================
@user_passes_test(is_admin)
def admin_notification_list(request):
    notifications = Notification.objects.all().order_by('-date')
    return render(request, 'gym/admin_notification_list.html', {'notifications': notifications})

@user_passes_test(is_admin)
def admin_notification_create(request):
    if request.method == 'POST':
        member_id = request.POST.get('member')
        title = request.POST.get('title')
        message = request.POST.get('message')
        member = get_object_or_404(Member, id=member_id) if member_id else None
        Notification.objects.create(member=member, title=title, message=message)
        messages.success(request, 'Notification sent successfully.')
        return redirect('admin_notification_list')
    members = Member.objects.all()
    return render(request, 'gym/notification_form.html', {'members': members})

# ================== ADMIN: REPORTS & ANALYTICS ==================
@user_passes_test(is_admin)
def admin_reports(request):
    total_revenue = Payment.objects.filter(status='Paid').aggregate(Sum('amount'))['amount__sum'] or 0
    total_members = Member.objects.count()
    attendance_count = Attendance.objects.count()
    
    # Optional: We could group by month for charts if needed, but a summary works to start.
    # For now, simple stats to display on reports dashboard.
    
    context = {
        'total_revenue': total_revenue,
        'total_members': total_members,
        'attendance_count': attendance_count,
    }
    return render(request, 'gym/admin_reports.html', context)

@login_required
def payment_receipt(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    # Check permissions
    if not (is_admin(request.user) or (hasattr(request.user, 'member_profile') and payment.member == request.user.member_profile)):
        messages.error(request, 'You do not have permission to view this receipt.')
        return redirect('home')
        
    return render(request, 'gym/payment_receipt.html', {'payment': payment})

# ================== MEMBER VIEWS ==================
@user_passes_test(is_member)
def member_dashboard(request):
    member = request.user.member_profile
    recent_payments = member.payments.all().order_by('-date')[:5]
    recent_attendance = member.attendance.all().order_by('-date', '-time_in')[:5]
    return render(request, 'gym/member_dashboard.html', {
        'member': member,
        'payments': recent_payments,
        'attendance': recent_attendance,
        'total_attendance': member.attendance.count(),
        'total_payments_amount': member.payments.filter(status='Paid').aggregate(Sum('amount'))['amount__sum'] or 0
    })

@user_passes_test(is_member)
def member_profile_update(request):
    member = request.user.member_profile
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.save()
        member.phone = request.POST.get('phone')
        member.address = request.POST.get('address')
        member.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('member_dashboard')
    return render(request, 'gym/member_profile.html', {'member': member})

@user_passes_test(is_member)
def member_payments(request):
    payments = request.user.member_profile.payments.all().order_by('-date')
    return render(request, 'gym/member_payments.html', {'payments': payments})

@user_passes_test(is_member)
def member_attendance(request):
    records = request.user.member_profile.attendance.all().order_by('-date', '-time_in')
    return render(request, 'gym/member_attendance.html', {'records': records})

@user_passes_test(is_member)
def member_checkout(request, pk):
    payment = get_object_or_404(Payment, pk=pk, member=request.user.member_profile)
    if payment.status == 'Paid':
        messages.info(request, 'This payment is already paid.')
        return redirect('member_payments')
    return render(request, 'gym/checkout.html', {'payment': payment})

@user_passes_test(is_member)
def member_process_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk, member=request.user.member_profile)
    if request.method == 'POST':
        # Simulated payment success
        payment.status = 'Paid'
        payment.save()
        messages.success(request, 'Payment successful! Thank you.')
        return redirect('member_payments')
    return redirect('member_checkout', pk=pk)

@user_passes_test(is_member)
def member_workouts(request):
    workouts = request.user.member_profile.workout_plans.all().order_by('-date_assigned')
    return render(request, 'gym/member_workouts.html', {'workouts': workouts})

@user_passes_test(is_member)
def member_diets(request):
    diets = request.user.member_profile.diet_plans.all().order_by('-date_assigned')
    return render(request, 'gym/member_diets.html', {'diets': diets})

@user_passes_test(is_member)
def member_notifications(request):
    # Fetch personal notifications and broadcast notifications
    member = request.user.member_profile
    from django.db.models import Q
    notifications = Notification.objects.filter(Q(member=member) | Q(member__isnull=True)).order_by('-date')
    
    # Mark personal notifications as read when viewed
    personal_unread = notifications.filter(member=member, is_read=False)
    for n in personal_unread:
        n.is_read = True
        n.save()
        
    return render(request, 'gym/member_notifications.html', {'notifications': notifications})
