from django.shortcuts import render

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / '.env'

# Load environment variables from .env file
print(f"DEBUG: Looking for .env at: {env_path}")
if env_path.exists():
    load_dotenv(dotenv_path=env_path)
    print("DEBUG: .env file found and loaded.")
else:
    print(f"DEBUG: .env file NOT found at {env_path}")

# Check for API Key in environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY not found in environment variables!")
else:
    # Print first and last 4 chars for safety to verify it matches user's key
    masked_key = f"{GEMINI_API_KEY[:4]}...{GEMINI_API_KEY[-4:]}"
    print(f"DEBUG: GEMINI_API_KEY loaded: {masked_key}")

# Configure the standard Generative AI SDK
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-flash-latest")

from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from .models import ChatMessage

# Create your views here.

@csrf_exempt
@require_http_methods(["POST"])
def register_user(request):
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        
        if not username or not password or not email:
            return JsonResponse({'error': 'Please provide username, password, and email'}, status=400)
        
        if User.objects.filter(username=username).exists():
            return JsonResponse({'error': 'Username already exists'}, status=400)
            
        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )
        return JsonResponse({'message': 'User registered successfully'}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def login_user(request):
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            
            return JsonResponse({
                'message': 'Login successful',
                'access': 'session_token', 
                'refresh': 'session_refresh'
            })
        else:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def reset_password(request):
    try:
        data = json.loads(request.body)
        username = data.get('username')
        email = data.get('email')
        new_password = data.get('password')
        
        if not username or not email or not new_password:
            return JsonResponse({'error': 'Please provide username, email, and new password'}, status=400)
        
        try:
            user = User.objects.get(username=username, email=email)
            user.password = make_password(new_password)
            user.save()
            return JsonResponse({'message': 'Password reset successfully'})
        except User.DoesNotExist:
            return JsonResponse({'error': 'Invalid username or email combination'}, status=404)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["GET"])
def get_chat_history(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    messages = ChatMessage.objects.filter(user=request.user).order_by('timestamp')
    history = [
        {
            'user_message': msg.user_message,
            'bot_response': msg.bot_response,
            'timestamp': msg.timestamp
        } for msg in messages
    ]
    return JsonResponse({'history': history})

@csrf_exempt
@require_http_methods(["POST"])
def chat_with_gemini(request):
    # Using is_authenticated which works with session
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required. Please login again.'}, status=401)
    
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '')
        
        if not user_message:
            return JsonResponse({'error': 'No message provided'}, status=400)
        
        # Using the standard SDK syntax
        response = model.generate_content(user_message)
        ai_response = response.text
        
        # Save to database
        ChatMessage.objects.create(
            user=request.user,
            user_message=user_message,
            bot_response=ai_response
        )
        
        return JsonResponse({'response': ai_response})
        
    except Exception as e:
        print(f"Gemini API Error: {str(e)}") 
        return JsonResponse({'error': str(e)}, status=500)

def chat_home(request):
    return render(request, 'chat.html')

