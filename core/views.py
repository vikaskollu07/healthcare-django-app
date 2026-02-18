from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, HttpResponse
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
import csv
import json

from .models import Profile, Claim, HealthcareRecord


# ===============================
# 🔒 Admin Role Decorator
# ===============================
def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'profile') and request.user.profile.role == 'ADMIN':
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden("Access Denied")
    return wrapper


# ===============================
# 🏠 Home
# ===============================
def home(request):
    return render(request, 'home.html')


# ===============================
# 🧑‍💻 Register
# ===============================
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, role='PATIENT')
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# ===============================
# 🔑 Login
# ===============================
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# ===============================
# 🚪 Logout
# ===============================
def user_logout(request):
    logout(request)
    return redirect('home')


# ===============================
# 📊 Dashboard (Analytics)
# ===============================
@login_required
def dashboard(request):

    total_patients = HealthcareRecord.objects.count()
    total_billing = HealthcareRecord.objects.aggregate(
        Sum('billing_amount')
    )['billing_amount__sum'] or 0

    # Gender Chart
    gender_data = HealthcareRecord.objects.values('gender').annotate(count=Count('id'))
    genders = [g['gender'] for g in gender_data]
    gender_counts = [g['count'] for g in gender_data]

    # Monthly Revenue
    monthly_data = HealthcareRecord.objects.annotate(
        month=TruncMonth('admission_date')
    ).values('month').annotate(
        total=Sum('billing_amount')
    ).order_by('month')

    months = [str(m['month']) for m in monthly_data]

    monthly_totals = [float(m['total']) for m in monthly_data]

    context = {
        'total_patients': total_patients,
        'total_billing': total_billing,
        'genders': json.dumps(genders),
        'gender_counts': json.dumps(gender_counts),
        'months': json.dumps(months),
        'monthly_totals': json.dumps(monthly_totals),
    }

    return render(request, 'dashboard.html', context)


# ===============================
# 🏥 Plans Page
# ===============================
def plans(request):
    return render(request, 'plans.html')


# ===============================
# 🔎 Search + Filters
# ===============================
@login_required
def search(request):
    records = HealthcareRecord.objects.all()

    hospital = request.GET.get('hospital')
    doctor = request.GET.get('doctor')

    if hospital:
        records = records.filter(hospital__icontains=hospital)

    if doctor:
        records = records.filter(doctor__icontains=doctor)

    return render(request, 'search.html', {'records': records})


# ===============================
# 📁 Submit Claim
# ===============================
@login_required
def submit_claim(request):
    if request.method == 'POST':
        description = request.POST.get('description')
        amount = request.POST.get('amount')

        Claim.objects.create(
            patient=request.user,
            description=description,
            amount=amount
        )

        return redirect('my_claims')

    return render(request, 'submit_claim.html')


# ===============================
# 📄 My Claims
# ===============================
@login_required
def my_claims(request):
    claims = Claim.objects.filter(patient=request.user)
    return render(request, 'my_claims.html', {'claims': claims})


# ===============================
# 🛠 Admin Manage Claims
# ===============================
@admin_required
def manage_claims(request):
    claims = Claim.objects.all()
    return render(request, 'manage_claims.html', {'claims': claims})


@admin_required
def update_claim_status(request, claim_id, status):
    claim = Claim.objects.get(id=claim_id)
    claim.status = status
    claim.save()
    return redirect('manage_claims')


# ===============================
# 📤 Export CSV
# ===============================
@login_required
def export_data(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="patients.csv"'

    writer = csv.writer(response)
    writer.writerow(['Name', 'Hospital', 'Condition', 'Billing'])

    records = HealthcareRecord.objects.all()

    for r in records:
        writer.writerow([r.name, r.hospital, r.medical_condition, r.billing_amount])

    return response
