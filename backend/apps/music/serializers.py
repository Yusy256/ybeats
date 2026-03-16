from django.db.models import Count
from rest_framework import serializers

from .models import Album, Artist, Comment, Download, Genre, Like, Song


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "name", "slug"]


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = [
            "id",
            "stage_name",
            "bio",
            "profile_image",
            "slug",
        ]


class AlbumSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(read_only=True)

    class Meta:
        model = Album
        fields = [
            "id",
            "title",
            "artist",
            "cover_image",
            "release_date",
            "description",
            "slug",
        ]


class SongListSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(read_only=True)
    album = AlbumSerializer(read_only=True)
    genres = GenreSerializer(many=True, read_only=True)

    class Meta:
        model = Song
        fields = [
            "id",
            "title",
            "artist",
            "album",
            "genres",
            "cover_image",
            "slug",
            "play_count",
            "release_date",
            "duration_seconds",
        ]


class SongDetailSerializer(SongListSerializer):
    likes_count = serializers.IntegerField(read_only=True)
    downloads_count = serializers.IntegerField(read_only=True)
    comments = serializers.SerializerMethodField()

    class Meta(SongListSerializer.Meta):
        fields = SongListSerializer.Meta.fields + [
            "audio_file",
            "is_published",
            "created_at",
            "updated_at",
            "likes_count",
            "downloads_count",
            "comments",
        ]

    def get_comments(self, obj):
        comments = obj.comments.filter(parent__isnull=True).order_by("-created_at")
        return CommentSerializer(comments, many=True).data


class DownloadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Download
        fields = ["id", "song", "user", "ip_address", "created_at"]
        read_only_fields = ["id", "user", "ip_address", "created_at"]


class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ["id", "user", "content", "parent", "replies", "created_at"]

    def get_replies(self, obj):
        return CommentSerializer(obj.replies.all(), many=True).data


class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ["id", "song", "user", "created_at"]
        read_only_fields = ["id", "user", "created_at"]
