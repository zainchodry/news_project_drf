from django.db import models
from django.conf import settings
from articles.models import Article

User = settings.AUTH_USER_MODEL


class Bookmark(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bookmarks"
    )

    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="bookmarks"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ["user", "article"]

    def __str__(self):
        return f"{self.user} bookmarked {self.article}"