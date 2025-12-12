from django.shortcuts import render, redirect, get_object_or_404  # pyright: ignore[reportMissingImports]
from django.contrib.auth.decorators import login_required  # pyright: ignore[reportMissingImports]
from django.db.models import Q  # pyright: ignore[reportMissingImports]
from django.http import JsonResponse  # pyright: ignore[reportMissingImports]
from .models import Applicant
from .forms import ApplicantForm

def apply_view(request):
    if request.method == 'POST':
        form = ApplicantForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('applications:thank_you')
    else:
        form = ApplicantForm()
    return render(request, 'applications/apply.html', {'form': form})

def thank_you(request):
    return render(request, 'applications/thank_you.html')

@login_required
def dashboard(request):
    qs = Applicant.objects.all().order_by('-created_at')
    query = request.GET.get('q')
    status = request.GET.get('status')
    role = request.GET.get('role')
    exp = request.GET.get('exp')

    if query:
        qs = qs.filter(Q(full_name__icontains=query) | Q(skills__icontains=query) | Q(email__icontains=query))
    if status:
        qs = qs.filter(status=status)
    if role:
        qs = qs.filter(applied_role__icontains=role)
    if exp:
        if exp == '0-1':
            qs = qs.filter(experience__lte=1)
        elif exp == '2-5':
            qs = qs.filter(experience__gte=2, experience__lte=5)
        elif exp == '5+':
            qs = qs.filter(experience__gte=5)

    # Dashboard statistics
    all_applicants = Applicant.objects.all()
    stats = {
        'total': all_applicants.count(),
        'new': all_applicants.filter(status='new').count(),
        'reviewed': all_applicants.filter(status='reviewed').count(),
        'shortlisted': all_applicants.filter(status='shortlisted').count(),
        'interview': all_applicants.filter(status='interview').count(),
        'rejected': all_applicants.filter(status='rejected').count(),
    }

    roles = Applicant.objects.exclude(applied_role='').values_list('applied_role', flat=True).distinct()
    context = {
        'applicants': qs,
        'roles': roles,
        'stats': stats,
        'status_choices': Applicant.STATUS_CHOICES
    }
    return render(request, 'applications/dashboard.html', context)

@login_required
def applicant_detail(request, pk):
    applicant = get_object_or_404(Applicant, pk=pk)
    context = {
        'applicant': applicant,
        'status_choices': Applicant.STATUS_CHOICES
    }
    return render(request, 'applications/applicant_detail.html', context)

@login_required
def update_status(request, pk):
    applicant = get_object_or_404(Applicant, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(Applicant.STATUS_CHOICES):
            old_status = applicant.status
            applicant.status = status
            applicant.save()
            
            # Add success message
            from django.contrib import messages
            old_status_display = dict(Applicant.STATUS_CHOICES)[old_status]
            new_status_display = dict(Applicant.STATUS_CHOICES)[status]
            if old_status != status:
                messages.success(request, f'Status updated from "{old_status_display}" to "{new_status_display}"')
            else:
                messages.info(request, f'Status is already "{new_status_display}"')
            
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'ok': True, 'status': applicant.status})
        return redirect('applications:applicant_detail', pk=pk)
    return redirect('applications:applicant_detail', pk=pk)

