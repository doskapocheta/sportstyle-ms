# auth-service/api/views.py
from django.shortcuts import render
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User  # ← ДОБАВИЛ ЭТУ СТРОКУ!
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


class RegisterForm(UserCreationForm):
    class Meta:
        model = User  # ← Теперь User определён
        fields = ["username", "email", "password1", "password2"]


def index(request):
    return JsonResponse({"service": "Auth Service", "status": "running", "port": 8001})


@csrf_exempt
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password1")
            user = authenticate(username=username, password=password)
            login(request, user)
            return JsonResponse(
                {
                    "success": True,
                    "message": "Пользователь успешно зарегистрирован!",
                    "user_id": user.id,
                    "username": user.username,
                }
            )
        else:
            return JsonResponse(
                {
                    "success": False,
                    "message": "Ошибка регистрации",
                    "errors": form.errors,
                },
                status=400,
            )
    else:
        return JsonResponse(
            {"success": False, "message": "Только POST запросы разрешены"}, status=405
        )
