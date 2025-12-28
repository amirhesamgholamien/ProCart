import os
from celery import Celery
# ۱. تنظیم متغیر محیطی تنظیمات جنگو برای سلری
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

# ۲. ساخت یک نمونه (Instance) از سلری
app = Celery('core')

# ۳. خواندن تنظیمات سلری از فایل settings.py (با پیشوند CELERY)
app.config_from_object('django.conf:settings', namespace='CELERY')

# ۴. گشتن خودکار در تمام اپلیکیشن‌ها برای پیدا کردن فایل tasks.py
app.autodiscover_tasks()