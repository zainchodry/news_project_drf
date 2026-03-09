from django.urls import path
from .views import *

urlpatterns = [

    path(
        "articles/<int:article_id>/bookmark/",
        ToggleBookmarkView.as_view()
    ),

    path(
        "my-bookmarks/",
        UserBookmarksView.as_view()
    ),

    path(
        "articles/<int:article_id>/bookmark-stats/",
        ArticleBookmarkStatsView.as_view()
    ),

]