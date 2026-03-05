from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('api/register/', views.register_user, name='register'),
    path('api/token/', views.login_user, name='login'),
    path('api/reset_password/', views.reset_password, name='reset_password'),
    path('api/chat/', views.chat_with_gemini, name='chat'),
    path('api/chat_history/', views.get_chat_history, name='history'),
]
