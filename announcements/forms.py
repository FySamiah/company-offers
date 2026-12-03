from django import forms
from .models import Inquiry

INPUT = "w-full border border-slate-300 rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-brand-500"


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ["name", "email", "phone", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": INPUT, "placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"class": INPUT, "placeholder": "Your email"}),
            "phone": forms.TextInput(attrs={"class": INPUT, "placeholder": "Phone (optional)"}),
            "message": forms.Textarea(attrs={"class": INPUT, "rows": 4,
                                             "placeholder": "Your message or application..."}),
        }