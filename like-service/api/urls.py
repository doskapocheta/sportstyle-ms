from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("toggle/", views.toggle_like, name="toggle_like"),
    path("count/<int:product_id>/", views.get_like_count, name="get_like_count"),
]
