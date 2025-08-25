from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.views.decorators.csrf import csrf_protect
from .forms import UnifiedLoginForm, MerchantForm
from .models import Merchant, Transaction
from django.contrib.auth.models import User

def is_superuser(user):
    return user.is_authenticated and user.is_superuser

def is_merchant(user):
    return user.is_authenticated and user.is_staff and not user.is_superuser

def is_normal_user(user):
    return user.is_authenticated and not user.is_staff and not user.is_superuser

@csrf_protect
def unified_login(request):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            return redirect('sneat_app:super_admin_dashboard')
        elif request.user.is_staff:
            return redirect('sneat_app:merchant_dashboard')
        else:
            return redirect('sneat_app:user_dashboard')
    
    if request.method == 'POST':
        form = UnifiedLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # Debug: Print user info
            print(f"Login successful for user: {user.username}")
            print(f"Is superuser: {user.is_superuser}")
            print(f"Is staff: {user.is_staff}")
            
            # Redirect based on user type with explicit URL
            if user.is_superuser:
                messages.success(request, f'Welcome back, Super Admin {user.username}!')
                print("Redirecting to superadmin dashboard")
                return redirect('/super-admin/dashboard/')
            elif user.is_staff:
                messages.success(request, f'Welcome back, Merchant {user.get_full_name()}!')
                return redirect('sneat_app:merchant_dashboard')
            else:
                messages.success(request, f'Welcome back, {user.get_full_name()}!')
                return redirect('sneat_app:user_dashboard')
        else:
            print(f"Login form errors: {form.errors}")
    else:
        form = UnifiedLoginForm()
    
    return render(request, 'auth/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('sneat_app:unified_login')

@login_required
def user_dashboard(request):
    if not is_normal_user(request.user):
        messages.error(request, 'Access denied.')
        return redirect('sneat_app:unified_login')
    
    context = {'user': request.user}
    return render(request, 'user/dashboard.html', context)

@login_required
def merchant_dashboard(request):
    if not is_merchant(request.user):
        messages.error(request, 'Access denied.')
        return redirect('sneat_app:unified_login')
    
    try:
        merchant = request.user.merchant_profile
        context = {
            'user': request.user,
            'merchant': merchant,
        }
        return render(request, 'merchant/dashboard.html', context)
    except Merchant.DoesNotExist:
        messages.error(request, 'Merchant profile not found.')
        return redirect('sneat_app:unified_login')

@login_required
@user_passes_test(is_superuser)
def super_admin_dashboard(request):
    total_merchants = Merchant.objects.count()
    active_merchants = Merchant.objects.filter(status='active').count()
    total_transactions = Transaction.objects.count()
    
    context = {
        'total_merchants': total_merchants,
        'active_merchants': active_merchants,
        'total_transactions': total_transactions,
        'recent_merchants': Merchant.objects.all()[:5],
    }
    return render(request, 'super_admin/dashboard.html', context)

@login_required
@user_passes_test(is_superuser)
def merchant_list(request):
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    
    merchants = Merchant.objects.all()
    
    if search_query:
        merchants = merchants.filter(
            Q(user__username__icontains=search_query) |
            Q(user__first_name__icontains=search_query) |
            Q(user__last_name__icontains=search_query) |
            Q(business_name__icontains=search_query)
        )
    
    if status_filter:
        merchants = merchants.filter(status=status_filter)
    
    paginator = Paginator(merchants, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
    }
    return render(request, 'super_admin/merchant_list.html', context)

@login_required
@user_passes_test(is_superuser)
@csrf_protect
def merchant_add(request):
    if request.method == 'POST':
        form = MerchantForm(request.POST)
        if form.is_valid():
            try:
                # Create the user first
                user = User.objects.create_user(
                    username=form.cleaned_data['username'],
                    email=form.cleaned_data['email'],
                    first_name=form.cleaned_data['first_name'],
                    last_name=form.cleaned_data['last_name'],
                    password=form.cleaned_data['password'],
                    is_staff=True  # Make them staff so they can access merchant dashboard
                )
                
                # Create the merchant profile
                merchant = form.save(commit=False)
                merchant.user = user
                merchant.save()
                
                messages.success(request, f'Merchant {user.get_full_name()} added successfully!')
                return redirect('sneat_app:merchant_list')
            except Exception as e:
                messages.error(request, f'Error creating merchant: {str(e)}')
    else:
        form = MerchantForm()
    
    return render(request, 'super_admin/merchant_form.html', {'form': form, 'title': 'Add Merchant'})

@login_required
@user_passes_test(is_superuser)
@csrf_protect
def merchant_edit(request, merchant_id):
    merchant = get_object_or_404(Merchant, id=merchant_id)
    
    if request.method == 'POST':
        form = MerchantForm(request.POST, instance=merchant)
        if form.is_valid():
            try:
                # Update the user information
                user = merchant.user
                user.username = form.cleaned_data['username']
                user.email = form.cleaned_data['email']
                user.first_name = form.cleaned_data['first_name']
                user.last_name = form.cleaned_data['last_name']
                
                # Update password if provided
                if form.cleaned_data['password']:
                    user.set_password(form.cleaned_data['password'])
                
                user.save()
                
                # Update the merchant information
                form.save()
                
                messages.success(request, f'Merchant {user.get_full_name()} updated successfully!')
                return redirect('sneat_app:merchant_list')
            except Exception as e:
                messages.error(request, f'Error updating merchant: {str(e)}')
    else:
        form = MerchantForm(instance=merchant)
    
    return render(request, 'super_admin/merchant_form.html', {'form': form, 'merchant': merchant, 'title': 'Edit Merchant'})

@login_required
@user_passes_test(is_superuser)
@csrf_protect
def merchant_delete(request, merchant_id):
    merchant = get_object_or_404(Merchant, id=merchant_id)
    
    if request.method == 'POST':
        merchant.delete()
        messages.success(request, 'Merchant deleted successfully!')
        return redirect('sneat_app:merchant_list')
    
    return render(request, 'super_admin/merchant_confirm_delete.html', {'merchant': merchant})

