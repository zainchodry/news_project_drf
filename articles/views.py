from rest_framework import viewsets, filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Article, Category, Tag
from .serializers import *
from .permissions import IsJournalistOrEditor


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ModelViewSet):

    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class ArticleViewSet(viewsets.ModelViewSet):

    queryset = Article.objects.all().order_by("-created_at")

    serializer_class = ArticleSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsJournalistOrEditor
    ]

    filter_backends = [filters.SearchFilter]

    search_fields = ["title", "content"]

    def get_queryset(self):

        queryset = Article.objects.filter(status="published")

        category = self.request.query_params.get("category")

        if category:
            queryset = queryset.filter(category__slug=category)

        return queryset

    def perform_create(self, serializer):

        serializer.save(author=self.request.user)

    def retrieve(self, request, *args, **kwargs):

        article = self.get_object()

        article.views_count += 1
        article.save()

        serializer = self.get_serializer(article)

        return Response(serializer.data)