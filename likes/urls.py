from django.urls import path
from .views import *

urlpatterns = [

    path(
        "articles/<int:article_id>/react/",
        ReactToArticleView.as_view()
    ),

    path(
        "articles/<int:article_id>/stats/",
        ArticleReactionStatsView.as_view()
    ),

    path(
        "articles/<int:article_id>/likes/",
        ArticleLikesListView.as_view()
    ),

    path(
        "articles/<int:article_id>/dislikes/",
        ArticleDislikesListView.as_view()
    ),

    path(
        "articles/<int:article_id>/my-reaction/",
        UserReactionView.as_view()
    ),

]