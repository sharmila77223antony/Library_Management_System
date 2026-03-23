import ssl
ssl._create_default_https_context = ssl._create_unverified_context


from django.core.mail import send_mail
from django.utils.timezone import now
from datetime import timedelta
from .models import Borrow


def send_due_reminders():

    tomorrow = now().date() + timedelta(days=1)

    borrows = Borrow.objects.filter(
        due_date=tomorrow,
        return_date=None,
        reminder_sent=False
    )

    for borrow in borrows:

        send_mail(
            subject="📚 Book Return Reminder",
            message=f"""
Hello {borrow.user.username},

Reminder: Please return the book "{borrow.book.title}" tomorrow.

Due Date: {borrow.due_date}

Thank you,
Library Management System
""",
            from_email="antonysharmila7@gmail.com",
            recipient_list=[borrow.user.email],
            fail_silently=False,
        )
        borrow.reminder_sent=True
        borrow.save()