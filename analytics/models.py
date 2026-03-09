from django.db import models
from django.conf import settings
from articles.models import Article

User = settings.AUTH_USER_MODEL


class ArticleView(models.Model):

    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="views"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    ip_address = models.GenericIPAddressField(null=True, blank=True)

    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.article.title} viewed"