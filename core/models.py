from django.db import models
from django.contrib.auth.models import User

class InternshipApplication(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_no = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    year_of_completion = models.IntegerField()
    age = models.PositiveIntegerField()
    college_name = models.CharField(max_length=200)
    gender = models.CharField(max_length=10)
    nationality = models.CharField(max_length=50)
    designation = models.CharField(max_length=100)

    aadhar_card = models.FileField(upload_to="aadhar_cards/")
    photo = models.ImageField(upload_to="photos/")
    resume = models.FileField(upload_to="resumes/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
