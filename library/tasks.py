from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from datetime import datetime

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    # for batch operation
    # over_due = []
    all_loans = Loan.objects.all()
    for loan in all_loans:
        if not loan.is_returned and loan.due_date > datetime.today():
            member_email = loan.member.user.email
            book_title = loan.book.title
            send_mail(
            subject='Due Date Passed!',
            message=f'Hello {loan.member.user.username},\n\nYou had loaned "{book_title}".\nThe due date is passed, please return the book.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=True,
        )
            # over_due.append(loan)

    