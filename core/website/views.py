from multiprocessing import context

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views import View
from django.views.generic import TemplateView
# Create your views here.
from django.contrib import messages
from .models import NewsLetterModel
from .forms import NewsLetterForm
from .tasks import newsletter_verify_email_task
import uuid




class IndexView(TemplateView):
    template_name = "website/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["newsletters_form"] = NewsLetterForm()
        return context
class AboutView(TemplateView):
    template_name = "website/about.html"

class ContactView(TemplateView):
    template_name = "website/contact.html"


  
class NewsLetterSubscribeView(View):
    def post(self, request):
        form = NewsLetterForm(request.POST)
        email = form.data.get('email')
        if form.is_valid():
            obj = form.save()
            obj.refresh_token()
            self.send_mail_logic(request, obj=obj)
            messages.success(request, "لینک تایید به ایمیل شما ارسال شد.")
            
        else:
            if 'email' in form.errors and email:
                obj = NewsLetterModel.objects.filter(email=email)
                if obj:
                    if obj.is_confirmed and obj.is_active:
                        messages.info(request, "شما قبلاً عضو شده‌اید و ایمیل شما تایید شده است.")
                    else:
                        obj.refresh_token()
                        self.send_mail_logic(request, obj=obj)
                        messages.success(request, "لینک تایید مجدداً برای شما ارسال شد.")
                else:
                    messages.error(request, "خطایی رخ داد. لطفاً دوباره تلاش کنید.")
            else:               
                messages.error(request, "لطفاً یک ایمیل معتبر وارد کنید.")
                
        return redirect('website:index')
    
    def send_mail_logic(self, request, obj):
        sub_link = request.build_absolute_uri(reverse("website:newsletter-subscribe-confirm", kwargs={"conf_num":obj.conf_num}))
        newsletter_verify_email_task.delay(obj.email, sub_link)

class NewsLetterSubscribeConfirmView(View):
    def get(self, request, conf_num):
        subscriber = get_object_or_404(NewsLetterModel, conf_num=conf_num)
        
        if subscriber.is_link_expired:
            return render(request, 'website/newsletter/newsletter_message.html', {
                'status': 'error',
                'title': 'لینک منقضی شده',
                'message': 'متأسفانه مهلت ۲۴ ساعته این لینک تمام شده است. لطفاً دوباره ثبت‌نام کنید.'
            })
        
        subscriber.is_confirmed = True
        subscriber.is_active = True
        subscriber.conf_num = uuid.uuid4().hex
        subscriber.save()
        
        return render(request, 'website/newsletter/newsletter_status_result.html', {
            'status': 'success',
            'title': 'تایید موفقیت‌آمیز',
            'message': 'ایمیل شما با موفقیت تایید شد. ممنون که عضو خبرنامه ما شدید!'
        })
    
class NewsLetterUnsubscribeView(View):
    def get(self, request, conf_num):
        subscriber = get_object_or_404(NewsLetterModel, conf_num=conf_num)
        subscriber.is_active = False
        subscriber.save()
        
        return render(request, 'website/newsletter/newsletter_status_result.html', {
            'status': 'success',
            'title': 'لغو اشتراک موفقیت‌آمیز',
            'message': 'شما با موفقیت از خبرنامه ما خارج شدید. امیدواریم دوباره شما را ببینیم!'
        })
    

    