from django.urls import path
from .consumers import test



ASGI_urlpatterns = [
    path("websocket",test.as_asgi())
]