# chatApi/asgi.py
import utils.session
import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.urls import path, re_path
import chat_room.routing

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "chatApi.settings")

django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            chat_room.routing.websocket_urlpatterns
        )
    ),
})
