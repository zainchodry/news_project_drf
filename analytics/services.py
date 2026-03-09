from .models import ArticleView


def track_article_view(article, user, ip):

    ArticleView.objects.create(
        article=article,
        user=user if user.is_authenticated else None,
        ip_address=ip
    )