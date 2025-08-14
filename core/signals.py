# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from django.core.mail import send_mail
# from django.conf import settings
# from .models import Visitor

# @receiver(post_save, sender=Visitor)
# def send_status_email(sender, instance, created, **kwargs):
#     if instance.reviewed:
#         if instance.is_selected:
#             subject = "Application Accepted"
#             message = f"""
# Dear {instance.first_name},

# Congratulations! Your application has been accepted. Please await further instructions.

# Regards,
# ONGC Team
# """
#         else:
#             subject = "Application Rejected"
#             message = f"""
# Dear {instance.first_name},

# Thank you for your application. After careful consideration, we regret to inform you that your application has not been accepted.

# Regards,
# ONGC Team
# """

#         send_mail(
#             subject,
#             message,
#             settings.DEFAULT_FROM_EMAIL,
#             [instance.email],
#             fail_silently=False,
#         )
