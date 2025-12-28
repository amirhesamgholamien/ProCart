from .tasks import send_password_reset_email_task  # تسکی که با هم نوشتیم
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth import forms as auth_forms
from django.forms import ValidationError


class AuthenticationForm(auth_forms.AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)

        if not user.is_verified:
            raise ValidationError("user is not verified")


class CeleryPasswordResetForm(PasswordResetForm):
    def send_mail(self, subject_template_name, email_template_name,
                  context, from_email, to_email, html_email_template_name=None):
        """
        این متد دقیقا همان جایی است که جنگو ایمیل می‌فرستد.
        ما اینجا به جای ارسال مستقیم، داده‌ها را به سلری می‌دهیم.
        """
        # استخراج لینک بازیابی از کانتکست جنگو
        # جنگو خودش uid و token را ساخته و در context قرار داده است
        protocol = context.get('protocol')
        domain = context.get('domain')
        uid = context.get('uid')
        token = context.get('token')

        reset_url = f"{protocol}://{domain}/accounts/password-reset-confirm/{uid}/{token}/"

        # سپردن ارسال به سلری
        send_password_reset_email_task.delay(to_email, reset_url)
