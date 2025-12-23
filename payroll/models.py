from django.db import models #imports djangos model systems which lets us define database tables as python classes

# Create your models here.


class Employee(models.Model):  #models.Model is the base class for all Django models.
    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100) # CharField is a text field with a max length
    email      = models.EmailField(unique=True) # email field that must be unique in the db
    job_title  = models.CharField(max_length=100, blank=True)#blank=True means that it can be empty
    hire_date  = models.DateField(null=True, blank=True)# null true means db can store null

    def __str__(self):
        return f"{self.first_name} {self.last_name}"  #Python’s string representation of an Employee, useful in admin and console.

class Payslip(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payslips')
    period_start = models.DateField()
    period_end   = models.DateField()
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    allowances   = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions   = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_pay      = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.net_pay = self.basic_salary + self.allowances - self.deductions
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Payslip: {self.employee} ({self.period_start} - {self.period_end})"
