from django.urls import path
from .consumers import ChatConsumer



ASGI_urlpatterns = [
    path("websocket/",ChatConsumer.as_asgi())
]