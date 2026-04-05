from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync


class ChatConsumer(WebsocketConsumer):
    
    def connect(self): 
        self.accept()
       
        self.send(' {"type":"accept", "status":"accepted"} ')

        async_to_sync(self.channel_layer.group_add)( "group_channels", self.channel_name)

        data = {

            "type":"receiver.function",
            "message":"hi my name is amirhosein",
            "last_name":"yekta"

            }
        


     


    def receive(self, text_data):
        print(text_data)

        self.send(' {"type":"event_arrive", "status":"arrived"} ')


    def disconnect(self, code): 
        print(code)
        print("Hello, the Connection is Disconnected or Stoped")         