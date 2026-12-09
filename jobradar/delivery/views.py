from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import JobApplication, SavedJob
from django.contrib import messages
from django.db.models import Sum
from django.db.models import Q
from .models import customer,JobNotification

def index(request):
    return render(request, 'delivery/index.html')


def open_signup(request):

    if request.method == 'POST':

        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address")

        if customer.objects.filter(username=username).exists():
            return HttpResponse("Duplicate username!")

        customer.objects.create(
            username=username,
            password=password,
            email=email,
            mobile=mobile,
            address=address
        )

        return render(request, "delivery/signin.html")

    return render(request, "delivery/signup.html")

def open_signin(request):
    return render(request, "delivery/signin.html")
def signin(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = customer.objects.get(
                username=username,
                password=password
            )

            if username.lower() == 'admin':

                request.session['is_admin'] = True
                return redirect('admin_home')

            else:

                request.session['jobseeker_id'] = user.id
                request.session['jobseeker_username'] = user.username
                return redirect('jobseeker_home')

        except customer.DoesNotExist:

            return render(request, 'delivery/signin.html', {
                'error': 'Invalid username or password!'
            })

    return render(request, 'delivery/signin.html')

def jobseeker_logout(request):

    request.session.flush()

    return redirect('open_signin')

from django.db.models import Sum

def admin_home(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    total_jobs = JobNotification.objects.count()

    active_job_openings = JobNotification.objects.filter(
        job_status='Active'
    ).aggregate(
        total=Sum('number_of_openings')
    )['total'] or 0

    print("TOTAL JOBS:", total_jobs)
    print("ACTIVE OPENINGS:", active_job_openings)

    return render(request, 'delivery/admin_home.html', {
        'total_jobs': total_jobs,
        'active_job_openings': active_job_openings
    })

def admin_logout(request):
    request.session.flush()
    return redirect('open_signin')

def open_add_job(request):
    return render(request, 'delivery/add_job.html')


def add_job(request):

    if request.method == 'POST':

        job_title = request.POST.get('job_title')
        company_name = request.POST.get('company_name')
        job_role = request.POST.get('job_role')
        employment_type = request.POST.get('employment_type')
        experience_required = request.POST.get('experience_required')
        job_location = request.POST.get('job_location')
        salary_package = request.POST.get('salary_package')
        number_of_openings = request.POST.get('number_of_openings')
        application_deadline = request.POST.get('application_deadline')
        job_status = request.POST.get('job_status')
        required_skills = request.POST.get('required_skills')
        apply_link = request.POST.get('apply_link')
        company_logo = request.POST.get('company_logo')
        job_description = request.POST.get('job_description')

        JobNotification.objects.create(
            job_title=job_title,
            company_name=company_name,
            job_role=job_role,
            employment_type=employment_type,
            experience_required=experience_required,
            job_location=job_location,
            salary_package=salary_package,
            number_of_openings=number_of_openings,
            application_deadline=application_deadline or None,
            job_status=job_status,
            required_skills=required_skills,
            apply_link=apply_link,
            company_logo=company_logo,
            job_description=job_description
        )

        return redirect('show_job')

    return render(request, 'delivery/add_job.html')

def show_job(request):
    if not request.session.get('is_admin'):
        return redirect('open_signin')

    job_notifications = JobNotification.objects.all()
    return render(request, 'delivery/show_job.html', {'job_notifications': job_notifications})


def open_update_job(request, job_id):
    if not request.session.get('is_admin'):
        return redirect('open_signin')

    job = get_object_or_404(JobNotification, id=job_id)
    return render(request, 'delivery/add_job.html', {'job': job, 'is_update': True})


def update_job(request, job_id):
    if not request.session.get('is_admin'):
        return redirect('open_signin')

    job = get_object_or_404(JobNotification, id=job_id)
    if request.method == 'POST':
        job.job_title = request.POST.get('job_title')
        job.company_name = request.POST.get('company_name')
        job.job_role = request.POST.get('job_role')
        job.employment_type = request.POST.get('employment_type')
        job.experience_required = request.POST.get('experience_required')
        job.job_location = request.POST.get('job_location')
        job.salary_package = request.POST.get('salary_package')
        job.number_of_openings = request.POST.get('number_of_openings')
        job.application_deadline = request.POST.get('application_deadline') or None
        job.job_status = request.POST.get('job_status')
        job.required_skills = request.POST.get('required_skills')
        job.apply_link = request.POST.get('apply_link')
        job.company_logo = request.POST.get('company_logo')
        job.job_description = request.POST.get('job_description')
        job.save()
        return redirect('show_job')

    return redirect('open_update_job', job_id=job.id)


def delete_job(request, job_id):
    if not request.session.get('is_admin'):
        return redirect('open_signin')

    job = get_object_or_404(JobNotification, id=job_id)
    job.delete()
    return redirect('show_job')


def open_manage_openings(request, job_id):
    return redirect('open_update_job', job_id=job_id)

def view_manage(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    return render(request, 'delivery/view_manage.html')

def view_job_by_id(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    job = None
    error = None

    if request.method == 'GET':
        job_id = request.GET.get('job_id', '').strip()

        if job_id:
            if job_id.isdigit():
                job = JobNotification.objects.filter(id=int(job_id)).first()

                if job is None:
                    error = "No job found with this Job ID."
            else:
                error = "Please enter a valid numeric Job ID."

    return render(request, 'delivery/view_job_by_id.html', {
        'job': job,
        'error': error
    })

def search_jobs(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    query = request.GET.get('q', '').strip()

    jobs = JobNotification.objects.none()

    if query:
        jobs = JobNotification.objects.filter(
            Q(job_title__icontains=query) |
            Q(company_name__icontains=query) |
            Q(job_role__icontains=query) |
            Q(required_skills__icontains=query)
        )

    return render(request, 'delivery/search_job.html', {
        'jobs': jobs,
        'query': query
    })

def jobseeker_home(request):

    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    jobs = JobNotification.objects.filter(job_status='Active')

    keyword = request.GET.get('keyword', '').strip()
    location = request.GET.get('location', '').strip()
    skills = request.GET.get('skills', '').strip()
    experience = request.GET.get('experience', '').strip()
    employment_type = request.GET.get('employment_type', '')

    if keyword:
        jobs = jobs.filter(
            Q(job_title__icontains=keyword) |
            Q(company_name__icontains=keyword) |
            Q(job_role__icontains=keyword)
        )

    if location:
        jobs = jobs.filter(job_location__icontains=location)

    if skills:
        jobs = jobs.filter(required_skills__icontains=skills)

    if experience:
        jobs = jobs.filter(experience_required__icontains=experience)

    if employment_type:
        jobs = jobs.filter(employment_type=employment_type)

    return render(request, 'delivery/jobseeker_home.html', {
        'jobs': jobs,
        'keyword': keyword,
        'location': location,
        'skills': skills,
        'experience': experience,
        'employment_type': employment_type,
        'username': request.session.get('jobseeker_username', '')
    })


def view_job_details(request, job_id):

    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    job = get_object_or_404(
        JobNotification,
        id=job_id,
        job_status='Active'
    )

    return render(request, 'delivery/view_details.html', {
        'job': job
    })


def saved_jobs(request):
    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    user = get_object_or_404(
        customer,
        id=request.session['jobseeker_id']
    )

    saved_jobs = SavedJob.objects.filter(
        jobseeker=user
    ).select_related('job')

    return render(request, 'delivery/save_job.html', {
        'saved_jobs': saved_jobs
    })


def save_job(request, job_id):
    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    job = get_object_or_404(
        JobNotification,
        id=job_id,
        job_status='Active'
    )
    user = get_object_or_404(
        customer,
        id=request.session['jobseeker_id']
    )

    SavedJob.objects.get_or_create(jobseeker=user, job=job)
    return redirect('saved_jobs')


def remove_saved_job(request, saved_id):
    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    if request.method == 'POST':
        saved = get_object_or_404(
            SavedJob,
            id=saved_id,
            jobseeker_id=request.session['jobseeker_id']
        )
        saved.delete()

    return redirect('saved_jobs')


def apply_for_job(request, job_id):

    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    job = get_object_or_404(
        JobNotification,
        id=job_id,
        job_status='Active'
    )

    user = get_object_or_404(
        customer,
        id=request.session['jobseeker_id']
    )

    if request.method == 'POST':

        if not job.apply_link:
            messages.error(request, 'Application link is not available.')
            return redirect('view_job_details', job_id=job.id)

        JobApplication.objects.get_or_create(
            jobseeker=user,
            job=job
        )

        return redirect(job.apply_link)

    return redirect('view_job_details', job_id=job.id)


def my_applications(request):
    if not request.session.get('jobseeker_id'):
        return redirect('open_signin')

    user = get_object_or_404(
        customer,
        id=request.session['jobseeker_id']
    )
    applications = JobApplication.objects.filter(
        jobseeker=user
    ).select_related('job').order_by('-applied_date')

    return render(request, 'delivery/my_applications.html', {
        'applications': applications
    })

def view_applications(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    applications = JobApplication.objects.select_related(
        'jobseeker',
        'job'
    ).order_by('-applied_date')

    return render(request, 'delivery/view_applications.html', {
        'applications': applications
    })

def view_candidates(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    candidates = JobApplication.objects.select_related(
        'jobseeker',
        'job'
    ).order_by('-applied_date')

    return render(request, 'delivery/view_candidates.html', {
        'candidates': candidates
    })

def manage_notifications(request):

    if not request.session.get('is_admin'):
        return redirect('open_signin')

    jobs = JobNotification.objects.all().order_by('-posted_date')

    return render(request, 'delivery/manage_notifications.html', {
        'jobs': jobs
    })