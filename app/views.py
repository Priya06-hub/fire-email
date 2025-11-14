from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render
from .forms import ContactForm

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            send_mail(
                subject=f"Message from {name}",
                message=message,
                from_email=email,
                recipient_list=[settings.EMAIL_HOST_USER],  # your email
            )
            return render(request, 'app/success.html')
    else:
        form = ContactForm()
    return render(request, 'app/contact.html', {'form': form})
