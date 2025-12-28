from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags

@shared_task
def send_password_reset_email_task(user_email, reset_link):
    subject = 'بازیابی رمز عبور - پرو کارت'
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [user_email]

    # ۱. متغیرهایی که می‌خواهیم در قالب HTML استفاده کنیم
    context = {
        'reset_link': reset_link,
        'user_email': user_email,
    }

    # ۲. تبدیل فایل HTML به رشته (String)
    html_message = render_to_string('accounts/email/password_reset_email.html', context)
    
    # ۳. ساخت یک نسخه متنی ساده (برای ایمیل‌لاینت‌های قدیمی که HTML باز نمی‌کنند)
    plain_message = strip_tags(html_message)

    # ۴. ارسال ایمیل با هر دو فرمت
    send_mail(
        subject,
        plain_message,
        from_email,
        recipient_list,
        html_message=html_message  # این خط جادو می‌کنه!
    )