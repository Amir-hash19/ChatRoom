from django.urls import re_path
from .consumers import ChatConsumer



ASGI_urlpatterns = [
    re_path(r"websocket/(?P<person_id>\w+)/$", ChatConsumer.as_asgi())
]