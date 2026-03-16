from django.shortcuts import render
from django.views.generic import View



class Main(View):
    
    def get(self, request):
        request.session["get_the_message_from_user"] = "hi this is amirhosein"
        return render(request=request, template_name="chat/main.html")
    
    



class Login(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/login.html")
    



class Register(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/register.html")
    


class Logout(View):
    
    def get(self, request):
        pass
    


class Home(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/home.html")
    



class ChatPerson(View):
    
    def get(self, request):
        return render(request=request, template_name="chat/chat_person.html")
    
