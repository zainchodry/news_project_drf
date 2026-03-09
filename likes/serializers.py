from rest_framework import serializers
from .models import ArticleReaction


class ArticleReactionSerializer(serializers.ModelSerializer):

    class Meta:
        model = ArticleReaction
        fields = [
            "id",
            "user",
            "article",
            "reaction",
            "created_at"
        ]
        read_only_fields = ["user"]