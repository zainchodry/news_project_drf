from rest_framework import serializers
from .models import Comment


class ReplySerializer(serializers.ModelSerializer):

    class Meta:
        model = Comment
        fields = ["id", "user", "content", "created_at"]


class CommentSerializer(serializers.ModelSerializer):

    replies = ReplySerializer(many=True, read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "user",
            "article",
            "parent",
            "content",
            "replies",
            "created_at"
        ]
        read_only_fields = ["user"]