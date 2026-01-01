from django import forms
# from django.core.validators import EmailValidator


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()

    message = forms.CharField(widget=forms.Textarea)

    # to send an email once the form is validated
    def send_email(self):
        print(
            f"Sending email from {self.cleaned_data['email']} with message: {self.cleaned_data['message']} to {self.cleaned_data['name']}")
