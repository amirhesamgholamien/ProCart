from django.contrib import admin
from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.shortcuts import render
from .models import  NewsLetterModel
from .forms import SendNewsLetterForm
from .tasks import send_bulk_newsletter_email_task
# Register your models here.

@admin.register(NewsLetterModel)
class NewsLetterAdmin(admin.ModelAdmin):
    model = NewsLetterModel
    list_display = ("id", "email", "created_date", "is_confirmed", "is_active")
    search_fields = ("email",)
    actions = ["send_newsletter_email_action"]

    def send_newsletter_email_action(self, request, queryset):

        valid_queryset = queryset.filter(is_confirmed=True, is_active=True)
        if "apply" in request.POST:
            form = SendNewsLetterForm(request.POST)
            if form.is_valid():
                subject = form.cleaned_data["subject"]
                message = form.cleaned_data["message"]
                
                user_id_list = list(valid_queryset.values_list("id", flat=True))

                if user_id_list:
                    send_bulk_newsletter_email_task.delay(user_id_list, subject, message)
                    self.message_user(request, f"خبرنامه برای {len(user_id_list)} نفر ارسال شد.", messages.SUCCESS)
                else:
                   self.message_user(request, "هیچ کاربر فعالی در لیست انتخابی نبود.", messages.WARNING)

                return HttpResponseRedirect(request.get_full_path())
       
        form = SendNewsLetterForm()

        return render(request, 'website/newsletter/newsletter_admin_intermediate.html', {
            'user_count': valid_queryset.count(),            
            'form': form,  
            'items':valid_queryset,               
            'action': 'send_newsletter_email_action' 
        })

        # متنی که در لیست کشویی ادمین نمایش داده می‌شود
    send_newsletter_email_action.short_description = "ارسال خبرنامه به کاربران انتخاب شده"
