from celery import shared_task
from django.core.mail import send_mail

@shared_task(bind=True, max_retries=3)
def send_email_task(self, email):
    print("🔥 TASK STARTED")
    print("📩 Sending to:", email)

    try:
        send_mail(
            subject="Test Email",
            message="Hello",
            from_email="yogeshkumbhakarn6643@gmail.com",
            recipient_list=[email],   # ✅ FIXED
            fail_silently=False,
        )
        return "Email Sent"

    except Exception as e:
        raise self.retry(exc=e, countdown=10)