from django.contrib import admin

# Register your models here.

from .models import Employee, Payslip

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'job_title')

@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ('employee', 'period_start', 'period_end', 'net_pay', 'created_at')
    list_filter = ('period_start', 'period_end')
