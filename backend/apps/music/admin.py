from django.contrib import admin

from .models import Album, Artist, Comment, Download, Genre, Like, Song


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ("stage_name", "user")
    search_fields = ("stage_name", "user__email")


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "release_date")
    search_fields = ("title", "artist__stage_name")


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "album", "play_count", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title", "artist__stage_name")


@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ("song", "user", "ip_address", "created_at")
    list_filter = ("created_at",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("song", "user", "created_at")
    search_fields = ("song__title", "user__email", "content")


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("song", "user", "created_at")
    search_fields = ("song__title", "user__email")
