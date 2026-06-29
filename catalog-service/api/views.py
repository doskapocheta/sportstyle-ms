from django.http import JsonResponse


def index(request):
    return JsonResponse(
        {"service": "Catalog Service", "status": "running", "port": 8002}
    )


def catalog(request):
    products = [
        {
            "id": 1,
            "name": "Худи оверсайз",
            "price": "3990",
            "description": "Черное, 100% хлопок",
        },
        {
            "id": 2,
            "name": "Футболка с принтом",
            "price": "1990",
            "description": "Белая, дышащая ткань",
        },
        {
            "id": 3,
            "name": "Тренировочные штаны",
            "price": "2990",
            "description": "Серые, с карманами",
        },
        {
            "id": 4,
            "name": "Ветровка Nike",
            "price": "4990",
            "description": "Синяя, непродуваемая",
        },
    ]
    return JsonResponse({"service": "Catalog", "products": products})


def about(request):
    return JsonResponse(
        {
            "service": "About",
            "message": "SPORTSTYLE - одежда для тех, кто стремится к победе",
        }
    )
