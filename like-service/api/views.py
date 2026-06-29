from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ProductLike
import json


def index(request):
    return JsonResponse({"service": "Like Service", "status": "running", "port": 8003})


@csrf_exempt
def toggle_like(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            product_id = int(data.get("product_id"))
            action = data.get("action")

            if action not in ["like", "dislike"]:
                return JsonResponse(
                    {"success": False, "error": "Неверное действие"}, status=400
                )

            existing_like = ProductLike.objects.filter(
                product_id=product_id, user=None
            ).first()

            if existing_like:
                if existing_like.like_type == action:
                    existing_like.delete()
                    message = "like_removed"
                else:
                    existing_like.like_type = action
                    existing_like.save()
                    message = "like_changed"
            else:
                ProductLike.objects.create(
                    product_id=product_id, user=None, like_type=action
                )
                message = "like_added"

            likes_count = ProductLike.objects.filter(
                product_id=product_id, like_type="like"
            ).count()

            return JsonResponse(
                {"success": True, "likes_count": likes_count, "user_action": message}
            )

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    return JsonResponse({"success": False, "error": "Только POST"}, status=400)


def get_like_count(request, product_id):
    try:
        likes_count = ProductLike.objects.filter(
            product_id=product_id, like_type="like"
        ).count()

        return JsonResponse({"success": True, "likes_count": likes_count})
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)
