from django.db.models import Count, F, Q
from rest_framework import filters, mixins, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Album, Artist, Comment, Download, Genre, Like, Song
from .serializers import (
    AlbumSerializer,
    ArtistSerializer,
    CommentSerializer,
    DownloadSerializer,
    GenreSerializer,
    LikeSerializer,
    SongDetailSerializer,
    SongListSerializer,
)


class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [permissions.AllowAny]


class ArtistViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer
    lookup_field = "slug"
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ["stage_name"]


class AlbumViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Album.objects.select_related("artist").all()
    serializer_class = AlbumSerializer
    lookup_field = "slug"
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "artist__stage_name"]


class SongViewSet(viewsets.ModelViewSet):
    lookup_field = "slug"
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "artist__stage_name", "genres__name", "album__title"]
    ordering_fields = ["play_count", "created_at", "release_date"]

    def get_queryset(self):
        queryset = (
            Song.objects.filter(is_published=True)
            .select_related("artist", "album")
            .prefetch_related("genres")
            .annotate(likes_count=Count("likes"), downloads_count=Count("downloads"))
        )
        artist_slug = self.request.query_params.get("artist")
        album_slug = self.request.query_params.get("album")
        genre_slug = self.request.query_params.get("genre")

        if artist_slug:
            queryset = queryset.filter(artist__slug=artist_slug)
        if album_slug:
            queryset = queryset.filter(album__slug=album_slug)
        if genre_slug:
            queryset = queryset.filter(genres__slug=genre_slug)

        return queryset

    def get_serializer_class(self):
        if self.action in ["retrieve"]:
            return SongDetailSerializer
        return SongListSerializer

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=True, methods=["post"], permission_classes=[permissions.AllowAny])
    def play(self, request, pk=None):
        song = self.get_object()
        song.play_count = F("play_count") + 1
        song.save(update_fields=["play_count"])
        song.refresh_from_db()
        return Response({"play_count": song.play_count})

    @action(detail=True, methods=["post"], permission_classes=[permissions.AllowAny])
    def download(self, request, pk=None):
        song = self.get_object()
        ip = request.META.get("REMOTE_ADDR")
        Download.objects.create(song=song, user=request.user if request.user.is_authenticated else None, ip_address=ip)
        return Response({"downloads": song.downloads.count()})

    @action(detail=False, methods=["get"], permission_classes=[permissions.AllowAny])
    def trending(self, request):
        songs = self.get_queryset().order_by("-play_count")[:20]
        serializer = SongListSerializer(songs, many=True, context={"request": request})
        return Response(serializer.data)


class SearchViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]

    def list(self, request):
        query = request.query_params.get("q", "").strip()
        if not query:
            return Response({"songs": [], "artists": []})

        songs = Song.objects.filter(
            Q(title__icontains=query)
            | Q(artist__stage_name__icontains=query)
            | Q(genres__name__icontains=query)
            | Q(album__title__icontains=query)
        ).distinct()[:20]
        artists = Artist.objects.filter(stage_name__icontains=query)[:20]
        return Response({
            "songs": SongListSerializer(songs, many=True, context={"request": request}).data,
            "artists": ArtistSerializer(artists, many=True, context={"request": request}).data,
        })


class CommentViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Comment.objects.all().select_related("user", "song")
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        song_id = self.request.query_params.get("song")
        qs = super().get_queryset()
        if song_id:
            qs = qs.filter(song__id=song_id)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LikeViewSet(mixins.CreateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        song_id = self.request.query_params.get("song")
        qs = super().get_queryset()
        if song_id:
            qs = qs.filter(song__id=song_id, user=self.request.user)
        return qs
