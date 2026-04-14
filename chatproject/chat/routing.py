from django.urls import re_path, path
from .consumers import ChatConsumer



ASGI_urlpatterns = [
    path("websocket/<int:id>", ChatConsumer.as_asgi())
]