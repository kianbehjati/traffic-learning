from django.shortcuts import render
from django.views.generic import FormView, View
from django.contrib.auth import login, authenticate, logout
from .forms import LoginForm,SignUpForm
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Create your views here.
class LoginView(FormView):

    form_class = LoginForm  # Replace with your actual form class
    template_name = 'auth/login.html'
    success_url = '/'

    def form_valid(self, form):
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        login_user = authenticate(request=self.request, username=username, password=password)
        if login_user is not None:
            login(self.request, login_user)
        if not login_user:
            form.add_error(None, "نام کاربری یا رمز عبور اشتباه است.")
            return self.form_invalid(form)
        return super().form_valid(form)

@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('home')  # Redirect to home

class SignUpView(FormView):
    form_class = SignUpForm
    template_name = 'auth/signup.html'
    success_url = '/'

    def form_valid(self, form):

        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        email = form.cleaned_data.get('email')
        # Here you would typically create a new user    

        User.objects.create_user(username=username, password=password, email=email)
        login_user = authenticate(request=self.request, username=username, password=password)   
        if login_user is not None:
            login(self.request, login_user)                                                                                                                        
        return super().form_valid(form)
    pass

class ProfileView(View):
    def get(self, request, *args, **kwargs):
        user = request.user
        if not user.is_authenticated:
            return redirect('login')
        return render(request, 'auth/profile.html', {'resaults': user.exam_resaults.all()})
    
    def post(self, request, *args, **kwargs):
        user = request.user
        if not user.is_authenticated:
            return redirect('login')
        # Handle any post request logic here, if needed
        email = request.POST.get('email')
        username = request.POST.get('username')

        ### email and username validation
        if email != user.email and email:
            if User.objects.filter(email=email).exists():
                return render(request, 'auth/profile.html', {'resaults': user.exam_resaults.all(), 'error': 'ایمیل تکراری است.'})
            user.email = email
        if username != user.username and username:
            user.username = username
        try:
            user.save()
        except:
            return render(request, 'auth/profile.html', {'resaults': user.exam_resaults.all(), 'error': 'نام کاربری یا ایمیل تکراری است.'})
        ### end of email and username validation
        
        return render(request, 'auth/profile.html', {'resaults': user.exam_resaults.all()})