from django.urls import path
from .views import *

urlpatterns = [

    path(
        "trending/",
        TrendingArticlesView.as_view()
    ),

    path(
        "most-liked/",
        MostLikedArticlesView.as_view()
    ),

    path(
        "most-commented/",
        MostCommentedArticlesView.as_view()
    ),

    path(
        "article-stats/<int:article_id>/",
        ArticleStatsView.as_view()
    ),

]