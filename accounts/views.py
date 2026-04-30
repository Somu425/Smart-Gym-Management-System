from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from accounts.models import CustomUser
from gym.models import Member

def admin_login(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            if user.is_admin or user.is_superuser:
                login(request, user)
                messages.success(request, f"Welcome back, Admin {user.username}!")
                return redirect('admin_dashboard')
            else:
                messages.error(request, "You do not have admin privileges.")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'accounts/admin_login.html')

def member_login(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            if user.is_member:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect('member_dashboard')
            else:
                messages.error(request, "You do not have member privileges.")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'accounts/member_login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')

def register_member(request):
    if request.method == 'POST':
        u_name = request.POST.get('username')
        p_word = request.POST.get('password')
        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        
        if CustomUser.objects.filter(username=u_name).exists():
            messages.error(request, "Username already exists. Please choose a different one.")
            return render(request, 'accounts/register.html')
            
        user = CustomUser.objects.create_user(
            username=u_name, 
            password=p_word, 
            first_name=f_name, 
            last_name=l_name, 
            is_member=True
        )
        
        Member.objects.create(
            user=user, 
            phone=phone, 
            address=address
        )
        
        messages.success(request, "Registration successful! You can now log in.")
        return redirect('member_login')
        
    return render(request, 'accounts/register.html')
