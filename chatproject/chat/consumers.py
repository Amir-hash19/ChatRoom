from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from .models import Message, UserChannel
from django.contrib.auth.models import User


class ChatConsumer(WebsocketConsumer):
    def connect(self): 
        self.accept()
        
        try:
            user_channel = UserChannel.objects.get(user=self.scope.get("user"))
            user_channel.channel_name = self.channel_name
            user_channel.save()
        except:
            user_channel = UserChannel()
            user_channel.user = self.scope.get("user")
            user_channel.channel_name = self.channel_name
            user_channel.save()    

        self.person_id = self.scope.get("url_route").get("kwargs").get("id")    


    def receive(self, text_data):
        text_data = json.loads(text_data) 
        message = text_data.get("message")
        try:
            other_user = User.objects.get(id=self.person_id)
        except User.DoesNotExist:
             self.send(text_data=json.dumps({
                 "error":"user DoesNot exists!"
            }))    
             return 
            
        
        new_message = Message()
        new_message.from_who = self.scope.get("user")
        new_message.to_who = other_user 
        new_message.message = message
        new_message.date = "2026-03-14"
        new_message.time = "10:10:10"
        new_message.has_been_seen = False
        new_message.save()
        
        data = {"type":"receiver_function",
                "type_of_data":"new_message",
                "data":text_data.get("message")}
       
        async_to_sync(self.channel_layer.send)(UserChannel.channel_name,data)
 

    def receiver_function(self, event):  
        print(event)  
        self.send(text_data=json.dumps(event))