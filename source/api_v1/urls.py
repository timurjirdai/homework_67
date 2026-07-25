from django.urls import path

from .views import (
    ArticleListCreateAPIView,
    ArticleDetailAPIView,
    CommentListCreateAPIView,
    CommentDetailAPIView,
)

app_name = "api_v1"

urlpatterns = [
    path("articles/", ArticleListCreateAPIView.as_view(), name="article-list"),
    path("articles/<int:pk>/", ArticleDetailAPIView.as_view(), name="article-detail"),
    path("articles/<int:pk>/comments/", CommentListCreateAPIView.as_view(), name="article-comments"),
    path("comments/<int:pk>/", CommentDetailAPIView.as_view(), name="comment-detail"),
]