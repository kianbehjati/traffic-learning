from django.shortcuts import render
from django.views.generic import TemplateView,FormView
from .models import ContactUs, AboutUs
from .forms import ContactUsForm

class ContactUsView(FormView):
    form_class = ContactUsForm  # Assuming you have a form class defined
    template_name = "Us/contact.html"
    success_url = '/'  # Redirect URL after successful form submission
    def form_valid(self, form):
        form.save()  # Save the contact us form data
        return super().form_valid(form)
    
class AboutUsView(TemplateView):
    template_name = "Us/about.html"

    def get_context_data(self, **kwargs):
        kwargs['obj'] = AboutUs.objects.first()
        return super().get_context_data(**kwargs)

