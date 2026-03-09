from rest_framework.views import APIView
from rest_framework.response import Response

from django.db.models import Count, Q

from articles.models import Article
from articles.serializers import ArticleSerializer


class TrendingArticlesView(APIView):

    def get(self, request):

        articles = Article.objects.annotate(
            total_views=Count("views")
        ).order_by("-total_views")[:10]

        serializer = ArticleSerializer(articles, many=True)

        return Response(serializer.data)


class MostLikedArticlesView(APIView):

    def get(self, request):

        articles = Article.objects.annotate(
            total_likes=Count("reactions", filter=Q(reactions__reaction="like"))
        ).order_by("-total_likes")[:10]

        serializer = ArticleSerializer(articles, many=True)

        return Response(serializer.data)


class MostCommentedArticlesView(APIView):

    def get(self, request):

        articles = Article.objects.annotate(
            total_comments=Count("comments")
        ).order_by("-total_comments")[:10]

        serializer = ArticleSerializer(articles, many=True)

        return Response(serializer.data)


class ArticleStatsView(APIView):

    def get(self, request, article_id):

        article = Article.objects.get(id=article_id)

        data = {
            "views": article.views.count(),
            "likes": article.reactions.filter(reaction="like").count(),
            "dislikes": article.reactions.filter(reaction="dislike").count(),
            "comments": article.comments.count(),
        }

        return Response(data)