from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from articles.models import Article
from .models import ArticleReaction
from .serializers import ArticleReactionSerializer
from django.shortcuts import get_object_or_404

class ReactToArticleView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, article_id):

        reaction_type = request.data.get("reaction")

        if reaction_type not in ["like", "dislike"]:
            return Response({"error": "Reaction must be like or dislike"})

        article = get_object_or_404(Article, id=article_id)

        reaction = ArticleReaction.objects.filter(
            user=request.user,
            article=article
        ).first()

        if reaction:

            if reaction.reaction == reaction_type:
                reaction.delete()

                return Response({
                    "message": "Reaction removed"
                })

            reaction.reaction = reaction_type
            reaction.save()

            return Response({
                "message": "Reaction updated"
            })

        ArticleReaction.objects.create(
            user=request.user,
            article=article,
            reaction=reaction_type
        )

        return Response({
            "message": "Reaction added"
        })


class ArticleReactionStatsView(APIView):

    def get(self, request, article_id):

        article = get_object_or_404(Article, id=article_id)

        likes = article.reactions.filter(reaction="like").count()

        dislikes = article.reactions.filter(reaction="dislike").count()

        return Response({
            "article": article_id,
            "likes": likes,
            "dislikes": dislikes
        })


class ArticleLikesListView(APIView):

    def get(self, request, article_id):

        likes = ArticleReaction.objects.filter(
            article_id=article_id,
            reaction="like"
        )

        serializer = ArticleReactionSerializer(likes, many=True)

        return Response(serializer.data)


class ArticleDislikesListView(APIView):

    def get(self, request, article_id):

        dislikes = ArticleReaction.objects.filter(
            article_id=article_id,
            reaction="dislike"
        )

        serializer = ArticleReactionSerializer(dislikes, many=True)

        return Response(serializer.data)


class UserReactionView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, article_id):

        reaction = ArticleReaction.objects.filter(
            article_id=article_id,
            user=request.user
        ).first()

        if not reaction:
            return Response({
                "reaction": None
            })

        return Response({
            "reaction": reaction.reaction
        })