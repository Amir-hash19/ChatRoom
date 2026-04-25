from django.shortcuts import render, redirect
from django.views.generic import View
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages 
from .forms import RegisterForm
from django.db import transaction
from .models import Message, UserChannel
from django.db.models import Q

class Main(View):
    
    def get(self, request):
        
        if request.user.is_authenticated:
            return redirect("home")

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
        logout(request)
        return redirect("main")
    


class Home(View):
    
    def get(self, request):
        if request.user.is_authenticated:

            users = User.objects.all()
            context = {"user":request.user,
                       "users":users}
            return render(request=request, template_name="chat/home.html", context=context)
        
        return redirect("main")
    



class ChatPerson(View): 
    
    def get(self, request, id):

        person = User.objects.get(id=id)
        me = request.user
        messages = Message.objects.filter(Q(from_who=me, to_who=person) | Q(to_who=me, from_who=person)).order_by('date','time')

        user_channel_name = UserChannel.objects.get(user=person)

        data = {
            "type":"recevier_function",
            "type_of_data":"the_message_has_been_seen_from_the_other"
        }
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.send)(user_channel_name.channel_name, data)


        messages_have_not_been_seen = Message.objects.filter(from_who=person, to_who=me)
        messages_have_not_been_seen.update(has_been_seen=True)
               


        context = {"person":person,
                   "me":me,
                   "messages":messages}
        
        return render(request=request, template_name="chat/chat_person.html", context=context)
    
