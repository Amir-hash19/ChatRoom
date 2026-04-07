from django.shortcuts import render, redirect
from django.views.generic import View
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages


class Main(View):
    
    def get(self, request):
        
        data = {
            "type":"receiver_function",
            "message":"hi this event is from the views"
        }

        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)("Group-Test1", data)

        return render(request=request, template_name="chat/main.html")
    
    



class Login(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/login.html")
    



class Register(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/register.html")
    
    def post(self, request):
        
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        
        errors = {}
        
        if not first_name:
            errors['first_name'] = 'first name must be set'
        
        if not last_name:
            errors['last_name'] = 'last name must be set'
        
        if not username:
            errors['username'] = 'username must be set'
        elif User.objects.filter(username=username).exists():
            errors['username'] = 'Enter a valid and uniqe username please'
        
        if not email:
            errors['email'] = 'email can not be empty!'
        elif User.objects.filter(email=email).exists():
            errors['email'] = 'Email is already exists!'
        
        if not password:
            errors['password'] = 'Enter password please'
        elif len(password) < 8:
            errors['password'] = 'password must be at least 8 charachter'

        
        if errors:
            for key, value in errors.items():
                messages.error(request, value)
            return render(request=request, template_name="chat/register.html")

        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

       
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, 'ثبت‌نام با موفقیت انجام شد!')
            return redirect('home')  

        messages.success(request, 'ثبت‌نام موفقیت‌آمیز بود! لطفاً وارد شوید.')
        return redirect('login')  


class Logout(View):
    
    def get(self, request):
        pass
    


class Home(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/home.html")
    



class ChatPerson(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/chat_person.html")
    
