from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .models import CustomUser


@require_http_methods(['GET', 'POST'])
def login_view(request):
    """Handle user login."""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard_overview')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_dashboard_user or user.is_staff:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('dashboard:dashboard_overview')
            else:
                messages.error(request, 'You do not have access to the dashboard.')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'users/login.html')


@login_required(login_url='users:login')
def logout_view(request):
    """Handle user logout."""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('users:login')
