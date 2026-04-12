from django.shortcuts import render, redirect
from django.views.generic import View
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages 
from .forms import RegisterForm
from django.db import transaction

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
    
    def post(self, request):
        
        data = request.POST.dict()
        username = data.get("username")
        password = data.get("password")

        user = authenticate(request=request, username=username, password=password)
        if user != None:
            login(request=request, user=user)
            return redirect("home")
        
        context = {"error":"there is something wrong"}
        return render(request=request, template_name='chat/login.html', context=context)
    



class Register(View):
    
    def get(self, request):
        form = RegisterForm()
        return render(request, "chat/register.html", {"form": form})
    
    
    def post(self, request):
        form = RegisterForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.set_password(form.cleaned_data["password"])
                    user.save()

                login(request, user)
                print("✅ Redirecting to home...")  
                messages.success(request, "registration Done!")
                return redirect("home")
            
            except Exception as e:
                messages.error(request, f"error : {str(e)}")
                return render(request, "chat/register.html", {"form":form})
        
        return render(request, "chat/register.html", {"form":form})
    



class Logout(View):
    
    def get(self, request):
        pass
    


class Home(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/home.html")
    



class ChatPerson(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/chat_person.html")
    
