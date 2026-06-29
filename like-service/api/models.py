from django.db import models
from django.contrib.auth.models import User


class ProductLike(models.Model):
    product_id = models.IntegerField(help_text="ID товара")
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="product_likes",
        null=True,
        blank=True,
    )
    like_type = models.CharField(
        max_length=10,
        choices=[("like", "Like"), ("dislike", "Dislike")],
        help_text="Тип реакции",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("product_id", "user")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username if self.user else 'Anonymous'} - {self.like_type} для товара {self.product_id}"
