from django.shortcuts import render, redirect
from .form import ContactForm

# Create your views here.

# this is the home page view function


def home_view(request):
    return render(request, 'form_app/home.html')

# Define the contact_view function to handle the contact form


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # get user first name only
            name = form.cleaned_data['name'].split()[0]
            form.send_email()
            return redirect('contact-success', name=name)
    else:
        form = ContactForm()
    context = {'form': form}
    return render(request, 'form_app/contact.html', context)


# Define the contact_success_view function to handle the success page

def contact_success_view(request, name):
    name = name.split()[0]  # get user first name only
    return render(request, 'form_app/contact_success.html', {'name': name})
