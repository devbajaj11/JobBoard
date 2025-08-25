from django.contrib import admin

from jobs.models import Application, Job


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "cover_letter")

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "description")