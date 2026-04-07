from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync


class ChatConsumer(WebsocketConsumer):
    
    def connect(self): 
        self.accept()
       


    def receive(self, text_data):
        print(text_data)




    def disconnect(self, code): 
        print(code)
        print("Hello, the Connection is Disconnected or Stoped")         