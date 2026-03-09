from django.db.models.signals import post_save
from django.dispatch import receiver

from likes.models import ArticleReaction
from .models import Notification


@receiver(post_save, sender=ArticleReaction)
def create_like_notification(sender, instance, created, **kwargs):

    if created and instance.reaction == "like":

        Notification.objects.create(
            recipient=instance.article.author,
            sender=instance.user,
            article=instance.article,
            notification_type="like",
            message=f"{instance.user} liked your article"
        )