from rest_framework.routers import DefaultRouter
from django.urls import include, path

from .views import (
    AlbumViewSet,
    ArtistViewSet,
    CommentViewSet,
    GenreViewSet,
    LikeViewSet,
    SearchViewSet,
    SongViewSet,
)

router = DefaultRouter()
router.register(r"genres", GenreViewSet, basename="genre")
router.register(r"artists", ArtistViewSet, basename="artist")
router.register(r"albums", AlbumViewSet, basename="album")
router.register(r"songs", SongViewSet, basename="song")
router.register(r"comments", CommentViewSet, basename="comment")
router.register(r"likes", LikeViewSet, basename="like")
router.register(r"search", SearchViewSet, basename="search")

urlpatterns = [
    path("", include(router.urls)),
]
