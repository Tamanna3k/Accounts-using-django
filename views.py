from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.views import generic

class SignUpView(generic.CreateView):
    from_class = UserCreationForm
    sucess_url = reverse_lazy('login')
    template_name = 'signup.html'
    