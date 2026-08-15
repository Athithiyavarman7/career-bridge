from django.db import models
from .settings import AUTH_USER_MODEL
from django.contrib.auth.models import AbstractUser

from jobportal import settings
class User(AbstractUser):
    choice=[
        ('jobseeker','jobseeker'),
        ('recruiter','recruiter')
    ]
    role=models.CharField(max_length=20,choices=choice)

    def __str__(self):
        return self.username



class Company(models.Model):
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,
                            on_delete=models.CASCADE,
                            related_name="company")
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    description=models.TextField(max_length=100)
    created_on=models.DateField(auto_now_add=True)


    def __str__(self):
        return self.name
class Jobs(models.Model):
    choice=[(
        'full time','full time'),
        ('partime','partime'
    )]

    company=models.ForeignKey(Company,on_delete=models.CASCADE,related_name="job")
    title=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=10, decimal_places=2)
    jobtype=models.CharField(max_length=20,choices=choice)


    def __str__(self):
        return self.title

from django.db import models

class Application(models.Model):

    STATUS_CHOICES = (
        ("PENDING", "Pending"),
        ("SHORTLISTED", "Shortlisted"),
        ("REJECTED", "Rejected"),
        ("HIRED", "Hired"),
    )

    applicant = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    job = models.ForeignKey(
        Jobs,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    resume = models.FileField(
        upload_to="resumes/",
        blank=True,
        null=True
    )

    cover_letter = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=["applicant","job"],
             name="unique_applicant_job")]

    def __str__(self):
        return f"{self.applicant.username} -> {self.job.title}"