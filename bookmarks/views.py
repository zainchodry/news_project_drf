from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from articles.models import Article
from .models import Bookmark
from .serializers import BookmarkSerializer
from django.shortcuts import get_object_or_404


class ToggleBookmarkView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, article_id):

        article = get_object_or_404(Article, id=article_id)

        bookmark = Bookmark.objects.filter(
            user=request.user,
            article=article
        ).first()

        if bookmark:
            bookmark.delete()

            return Response({
                "message": "Bookmark removed"
            })

        Bookmark.objects.create(
            user=request.user,
            article=article
        )

        return Response({
            "message": "Article bookmarked"
        })


class UserBookmarksView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        bookmarks = Bookmark.objects.filter(user=request.user)

        serializer = BookmarkSerializer(bookmarks, many=True)

        return Response(serializer.data)


class ArticleBookmarkStatsView(APIView):

    def get(self, request, article_id):

        count = Bookmark.objects.filter(
            article_id=article_id
        ).count()

        return Response({
            "article": article_id,
            "bookmarks": count
        })