from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Application
from notifications.models import Notification

@receiver(post_save, sender=Application)
def notify_on_application(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.candidate,
            message=f"You applied to '{instance.job.title}'"
        )
        Notification.objects.create(
            user=instance.job.created_by,
            message=f"{instance.candidate.username} applied to your job '{instance.job.title}'"
        )
