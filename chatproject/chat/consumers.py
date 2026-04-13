from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from .models import Message, UserChannel
from django.contrib.auth.models import User


class ChatConsumer(WebsocketConsumer):
    
    def connect(self): 
        self.person_id = self.scope["url_route"]["kwargs"]["person_id"]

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
       


    def receive(self, text_data):
        text_data = json.loads(text_data)
        message = text_data.get("message")

        new_message = Message()
        new_message.from_who = self.scope.get("user")
        new_message.to_who = User.objects.get(id=self.person_id)
        new_message.message = message
        new_message.date = "2026-03-14"
        new_message.time = "10:10:10"
        new_message.has_been_seen = False
        new_message.save()




    def receiver_function(self, the_data_will_come_from_the_layer):
        print(the_data_will_come_from_the_layer) 