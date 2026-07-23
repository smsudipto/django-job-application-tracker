from django.shortcuts import render, redirect, get_object_or_404
from .models import JobApplication
from .forms import JobApplicationForm

# 1. Dashboard/Home View
def home(request):
    total = JobApplication.objects.count()
    applied = JobApplication.objects.filter(status='Applied').count()
    interview = JobApplication.objects.filter(status='Interview').count()
    offer = JobApplication.objects.filter(status='Offer').count()
    accepted = JobApplication.objects.filter(status='Accepted').count()
    rejected = JobApplication.objects.filter(status='Rejected').count()

    context = {
        'total': total,
        'applied': applied,
        'interview': interview,
        'offer': offer,
        'accepted': accepted,
        'rejected': rejected,
    }
    return render(request, 'home.html', context)

# 2. All Jobs List View
def job_list(request):
    jobs = JobApplication.objects.all().order_by('-application_date')
    return render(request, 'jobs/list.html', {'jobs': jobs})

# 3. Create Job View
def job_create(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobApplicationForm()
    return render(request, 'jobs/create.html', {'form': form})

# 4. Job Detail View
def job_detail(request, pk):
    job = get_object_or_404(JobApplication, pk=pk)
    return render(request, 'jobs/detail.html', {'job': job})

# 5. Update Job View
def job_update(request, pk):
    job = get_object_or_404(JobApplication, pk=pk)
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobApplicationForm(instance=job)
    return render(request, 'jobs/update.html', {'form': form, 'job': job})

# 6. Delete Job View
def job_delete(request, pk):
    job = get_object_or_404(JobApplication, pk=pk)
    if request.method == 'POST':
        job.delete()
        return redirect('job_list')
    return render(request, 'jobs/delete.html', {'job': job})