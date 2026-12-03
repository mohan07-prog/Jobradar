from django.test import TestCase
from django.urls import reverse

from .models import customer, JobNotification, SavedJob


class JobseekerSignInTests(TestCase):
    def test_signin_redirects_to_jobseeker_home(self):
        user = customer.objects.create(
            username='test-jobseeker',
            password='test-password',
            email='test@example.com',
            mobile='1234567890',
            address='Test address',
        )

        response = self.client.post(reverse('signin'), {
            'username': user.username,
            'password': user.password,
        })

        self.assertRedirects(response, reverse('jobseeker_home'))
        response = self.client.get(response.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'delivery/jobseeker_home.html')

    def test_invalid_signin_shows_error(self):
        response = self.client.post(reverse('signin'), {
            'username': 'missing-user',
            'password': 'wrong-password',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid username or password!')


class JobSearchTests(TestCase):
    def setUp(self):
        session = self.client.session
        session['is_admin'] = True
        session.save()
        JobNotification.objects.create(
            job_title='Python Developer',
            company_name='Radar Inc',
            job_role='Backend Developer',
            job_description='Build APIs',
            required_skills='Python, Django',
            experience_required='2 years',
            job_location='Hyderabad',
            salary_package='5 LPA',
        )

    def test_search_uses_existing_template_and_finds_job(self):
        response = self.client.get(reverse('search_jobs'), {'q': 'Python'})

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'delivery/search_job.html')
        self.assertContains(response, 'Python Developer')


class SavedJobTests(TestCase):
    def setUp(self):
        self.user = customer.objects.create(
            username='saved-user',
            password='test-password',
            email='saved@example.com',
            mobile='9876543210',
            address='Test address',
        )
        self.job = JobNotification.objects.create(
            job_title='Django Developer',
            company_name='JobRadar',
            job_role='Backend Developer',
            job_description='Build Django applications',
            required_skills='Python, Django',
            experience_required='1 year',
            job_location='Bangalore',
            salary_package='6 LPA',
            job_status='Active',
        )
        session = self.client.session
        session['jobseeker_id'] = self.user.id
        session['jobseeker_username'] = self.user.username
        session.save()

    def test_save_job_creates_saved_record(self):
        response = self.client.post(reverse('save_job', args=[self.job.id]))

        self.assertRedirects(response, reverse('saved_jobs'))
        self.assertTrue(
            SavedJob.objects.filter(jobseeker=self.user, job=self.job).exists()
        )

    def test_jobseeker_dashboard_submits_save_job_form(self):
        response = self.client.get(reverse('jobseeker_home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, f'method="POST" action="{reverse("save_job", args=[self.job.id])}"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')

    def test_save_job_is_idempotent(self):
        for _ in range(2):
            self.client.post(reverse('save_job', args=[self.job.id]))

        self.assertEqual(
            SavedJob.objects.filter(jobseeker=self.user, job=self.job).count(),
            1
        )

    def test_save_job_requires_signin(self):
        self.client.session.flush()

        response = self.client.post(reverse('save_job', args=[self.job.id]))

        self.assertRedirects(response, reverse('open_signin'))
