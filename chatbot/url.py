from django.conf.urls import url,include
from chatbot import views
from django.urls import path

urlpatterns = [
    path('chatbot/', views.chatbot),
]