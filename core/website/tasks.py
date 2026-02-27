from celery import shared_task
from django.core.mail import send_mail, get_connection, EmailMultiAlternatives
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import NewsLetterModel
   
@shared_task
def newsletter_verify_email_task(user_email, sub_link):
    subject = 'خبرنامه'
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [user_email]

    # ۱. متغیرهایی که می‌خواهیم در قالب HTML استفاده کنیم
    context = {
        'sub_link': sub_link,
        'user_email': user_email,
    }
    # ۲. تبدیل فایل HTML به رشته (String)
    html_message = render_to_string('website/newsletter/newsletter_verify_email.html', context)
    
    # ۳. ساخت یک نسخه متنی ساده (برای ایمیل‌لاینت‌های قدیمی که HTML باز نمی‌کنند)
    plain_message = strip_tags(html_message)

    # ۴. ارسال ایمیل با هر دو فرمت
    send_mail(
        subject,
        plain_message,
        from_email,
        recipient_list,
        html_message=html_message 
    )

@shared_task
def send_bulk_newsletter_email_task(user_id_list, subject, message):
    from_email = settings.DEFAULT_FROM_EMAIL
    
    connection = get_connection()
    connection.open()

    users = NewsLetterModel.objects.filter(id__in=user_id_list)
    emails = []

    for user in users:
        context = {
            'subject': subject,
            'message': message,
            'un_sub_link': f"{settings.BASE_URL}/newsletter-unsubscribe/{user.conf_num}/",
        }
       
        html_message = render_to_string('website/newsletter/newsletter_bulk_email.html', context)
        text_message = strip_tags(html_message)

        msg = EmailMultiAlternatives(subject, text_message, from_email, [user.email], connection=connection)
        msg.attach_alternative(html_message, "text/html")
       
        emails.append(msg)

    connection.send_messages(emails)
    connection.close()