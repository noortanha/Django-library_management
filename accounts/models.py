from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator



class Author(models.Model):
    name = models.CharField(max_length=100)
    biography = models.TextField(max_length=300)
    joined_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=11, validators=[MinLengthValidator(10), MaxLengthValidator(10)])
    address = models.TextField()
    membership_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name