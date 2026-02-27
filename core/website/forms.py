from django import forms
from .models import NewsLetterModel

class NewsLetterForm(forms.ModelForm):
    class Meta:
        model = NewsLetterModel
        fields = ["email"]
        widgets = {
            'email': forms.EmailInput(attrs={
                'class':"form-control",
                'placeholder':"ایمیل خود را وارد کنید...."
            })
        }

class SendNewsLetterForm(forms.Form):
    subject = forms.CharField(max_length=255, widget=forms.TextInput(attrs={
        'class':"form-control",
        'placeholder':"موضوع ایمیل را وارد کنید...."
    }))
    message = forms.CharField(widget=forms.Textarea(attrs={
        'class':"form-control",
        'placeholder':"متن ایمیل را وارد کنید...."
    }))