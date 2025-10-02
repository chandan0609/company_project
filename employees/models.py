from django.db import models
from departments.models import Department
from django.urls import reverse

# Create your models here.
class Employee(models.Model):
    empid = models.AutoField(primary_key=True)
    name = models.CharField(max_length = 100,null = False)
    designation = models.CharField(max_length = 100)
    #age = models.IntegerField()
    department = models.ForeignKey(Department,on_delete=models.CASCADE)

    def __str__ (self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('employee_detail',args=[str(self.empid)])