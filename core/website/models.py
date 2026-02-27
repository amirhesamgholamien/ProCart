from django.db import models
from datetime import timedelta
import uuid
from django.utils import timezone
# Create your models here.

class NewsLetterModel(models.Model):
    email = models.EmailField(unique=True)
    conf_num = models.CharField(max_length=64, default=uuid.uuid4)
    is_confirmed = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    
    @property
    def is_link_expired(self):
        return timezone.now() > self.created_date + timedelta(days=1)
    
    def refresh_token(self):
        self.conf_num = uuid.uuid4().hex
        self.created_date = timezone.now()
        self.save()
  