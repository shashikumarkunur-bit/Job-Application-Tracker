from django.contrib import admin
from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('position', 'company', 'user', 'status', 'applied_on')
    list_filter = ('status', 'applied_on')
    search_fields = ('company', 'position', 'user__username')
