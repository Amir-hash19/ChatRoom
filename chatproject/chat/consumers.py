from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from .models import Message, UserChannel
from django.contrib.auth.models import User
from django.utils import timezone


class ChatConsumer(WebsocketConsumer):
    def connect(self): 

        user = self.scope.get("user")

        if not user or not user.is_authenticated:
            print("not authenticated")
            self.close()
            return
        
        self.user = user
        self.person_id = self.scope.get("url_route").get("kwargs").get("id") 

        user_channel, created = UserChannel.objects.get_or_create(
            user=user,
            defaults={"channel_name": self.channel_name}
        )

        if not created:
            user_channel.channel_name = self.channel_name
            user_channel.save()
        
        self.user_channel = user_channel

        self.accept()
        
        print(f"{user.username} is connected!")
           

        

    def receive(self, text_data):
        received_data = json.loads(text_data) 
        try:
            other_user = User.objects.get(id=self.person_id)
        except User.DoesNotExist:
                self.send(text_data=json.dumps({
                    "error": "user DoesNot exists!"
                }))    
                return 

        if received_data.get("type") == "new_message":
            message = received_data.get("message")
            now = timezone.now()   

            new_message = Message()
            new_message.from_who = self.scope.get("user")
            new_message.to_who = other_user 
            new_message.message = message
            new_message.date = now.date()
            new_message.time = now.time()
            new_message.has_been_seen = False
            new_message.save()

            try:
                user_channel_name = UserChannel.objects.get(user=other_user)

                data = {
                    "type": "receiver_function",
                    "type_of_data": "new_message",
                    "data": message,
                    "date":str(now.date()),
                    "time":str(now.time())
                }

                async_to_sync(self.channel_layer.send)(
                    user_channel_name.channel_name, 
                    data
                )
            except UserChannel.DoesNotExist:
                self.send(text_data=json.dumps({
                    "error": "User is not online!"
                }))

        elif received_data.get("type") == "i_have_seen_the_messages":
            try:
                user_channel_name = UserChannel.objects.get(user=other_user)

                data = {
                "type": "receiver_function",
                "type_of_data": "the_message_has_been_seen_from_the_other",

                }
                async_to_sync(self.channel_layer.send)(
                    user_channel_name.channel_name, 
                    data
                )

                messages_have_not_been_seen = Message.objects.filter(from_who=other_user, to_who=self.scope.get("user"))
                messages_have_not_been_seen.update(has_been_seen=True)
               
            except UserChannel.DoesNotExist:
                self.send(text_data=json.dumps({
                    "error": "User is not online!"
                }))





    def receiver_function(self, event):  
        print(event)  
        self.send(text_data=json.dumps(event))