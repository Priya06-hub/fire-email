from django import forms
from .models import contactmsg

class ContactForm(forms.ModelForm):
    class Meta:
        model = contactmsg
        fields = ['name', 'email', 'message']
