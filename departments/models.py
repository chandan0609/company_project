from django.db import models
from django.urls import reverse
# Create your models here.
class Department(models.Model):
    id = models.AutoField(primary_key = True)
    deptname = models.CharField(max_length = 100)
    hod = models.CharField(max_length = 100)
    location = models.CharField(max_length = 100)

    def __str__(self):
        return self.deptname
    def get_absolute_url(self):
        """
        This is a convention in Django models. When you define get_absolute_url() in a model, Django knows how to get the canonical URL for an object.
        Why use it?

        It’s used by Django’s admin and generic views to redirect after creating or updating an object.
        It makes your model more self-contained and reusable.
        """
        return reverse('department_detail',args=[str(self.id)])