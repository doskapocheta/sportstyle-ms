from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import requests
import json


def index(request):
    return JsonResponse(
        {"service": "Notification Service", "status": "running", "port": 8004}
    )


@csrf_exempt
def send_telegram_message(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            name = data.get("name", "")
            email = data.get("email", "")
            message = data.get("message", "")

            text = f"""📩 *Новое сообщение с сайта SPORTSTYLE*

👤 *Имя:* {name}
📧 *Email:* {email}

💬 *Сообщение:*
{message}"""

            url = (
                f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
            )
            payload = {
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": text,
                "parse_mode": "Markdown",
            }

            response = requests.post(url, json=payload, timeout=10)

            if response.status_code == 200:
                return JsonResponse(
                    {"success": True, "message": "Сообщение отправлено!"}
                )
            else:
                return JsonResponse(
                    {"success": False, "message": "Ошибка Telegram API"}, status=500
                )

        except Exception as e:
            return JsonResponse(
                {"success": False, "message": f"Ошибка: {str(e)}"}, status=500
            )

    return JsonResponse({"success": False, "message": "Только POST"}, status=400)
