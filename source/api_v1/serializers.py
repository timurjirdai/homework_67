from rest_framework import serializers
from articles.models import Article, Comment
from articles.models.tags import Tag


class ArticleSerializer(serializers.ModelSerializer):
    author_id = serializers.IntegerField(read_only=True)
    tags = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        required=False
    )

    class Meta:
        model = Article
        fields = ("id", "title", "content", "author_id", "status", "tags", "created_at", "updated_at",)
        read_only_fields = ("id", "author_id", "created_at", "updated_at")


class CommentSerializer(serializers.ModelSerializer):
    author_id = serializers.IntegerField(read_only=True)
    article_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "text", "author_id", "article_id", "created_at", "updated_at",)
        read_only_fields = ("id", "author_id", "article_id", "created_at", "updated_at")