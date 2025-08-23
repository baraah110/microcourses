from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Enrollment
from .services.notifications import send_enrollment_notification

@receiver(post_save , sender=Enrollment)
def notify_enrollment(sender, instance, created, **kwargs):
    if created:
        send_enrollment_notification(instance.student, instance.course)