from django.db import models

# Create your models here.
class customer(models.Model):
    username = models.CharField(max_length = 20)
    password = models.CharField(max_length = 20)
    email = models.CharField(max_length = 20)
    mobile = models.CharField(max_length = 10)
    address = models.CharField(max_length = 50)

class JobNotification(models.Model):

    EMPLOYMENT_TYPES = (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
    )

    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
    )

    job_title = models.CharField(max_length=200)

    company_name = models.CharField(max_length=200)

    job_description = models.TextField()

    job_role = models.CharField(max_length=150)

    required_skills = models.CharField(max_length=300)

    experience_required = models.CharField(max_length=100)

    job_location = models.CharField(max_length=150)

    employment_type = models.CharField(
        max_length=50,
        choices=EMPLOYMENT_TYPES,
        default='Full-Time'
    )

    salary_package = models.CharField(max_length=100)

    number_of_openings = models.PositiveIntegerField(default=1)

    application_deadline = models.DateField(
        null=True,
        blank=True
    )

    apply_link = models.URLField(
        max_length=500,
        blank=True,
        default=''
    )

    posted_date = models.DateTimeField(auto_now_add=True)

    job_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    company_logo = models.URLField(
        max_length=500,
        blank=True
    )

    posted_by = models.ForeignKey(
        customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )


# Model alias
Job = JobNotification

class SavedJob(models.Model):
    jobseeker = models.ForeignKey(
        customer,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )

    saved_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('jobseeker', 'job')

    def __str__(self):
        return self.job.job_title


class JobApplication(models.Model):
    STATUS_CHOICES = (
        ('Applied', 'Applied'),
        ('In Review', 'In Review'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
    )

    jobseeker = models.ForeignKey(
        customer,
        on_delete=models.CASCADE
    )
    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )
    applied_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Applied'
    )

    class Meta:
        unique_together = ('jobseeker', 'job')

    def __str__(self):
        return f"{self.jobseeker.username} - {self.job.job_title}"