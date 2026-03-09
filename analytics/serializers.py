from rest_framework import serializers
from .models import ArticleView


class ArticleViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ArticleView
        fields = "__all__"