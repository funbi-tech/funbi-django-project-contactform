from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Enter Your Name")
    email = forms.EmailField(label="Enter Your Email")
    message = forms.CharField(widget=forms.Textarea, label="Write Your Message here")