from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify


def upload_song_audio_path(instance, filename):
    # Store songs under media/songs/{artist_slug}/{song_slug}.mp3
    artist_slug = instance.artist.slug if instance.artist else "unknown"
    return f"songs/{artist_slug}/{instance.slug}/{filename}"


def upload_cover_image_path(instance, filename):
    return f"covers/{instance.slug}/{filename}"


class Genre(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Artist(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="artist_profile"
    )
    stage_name = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="artists/avatars/", blank=True, null=True)
    slug = models.SlugField(max_length=150, unique=True)

    def __str__(self):
        return self.stage_name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.stage_name)
        super().save(*args, **kwargs)


class Album(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="albums")
    cover_image = models.ImageField(upload_to="albums/covers/", blank=True, null=True)
    release_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    slug = models.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ["-release_date", "title"]

    def __str__(self):
        return f"{self.title} — {self.artist}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.artist.stage_name}-{self.title}")
        super().save(*args, **kwargs)


class Song(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="songs")
    album = models.ForeignKey(
        Album, on_delete=models.SET_NULL, related_name="songs", null=True, blank=True
    )
    genres = models.ManyToManyField(Genre, related_name="songs", blank=True)
    audio_file = models.FileField(
        upload_to=upload_song_audio_path,
        validators=[FileExtensionValidator(allowed_extensions=["mp3", "wav", "m4a"])],
    )
    cover_image = models.ImageField(upload_to=upload_cover_image_path, blank=True, null=True)
    duration_seconds = models.PositiveIntegerField(null=True, blank=True)
    release_date = models.DateField(null=True, blank=True)
    slug = models.SlugField(max_length=200, unique=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    play_count = models.PositiveBigIntegerField(default=0)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-play_count"]),
            models.Index(fields=["slug"]),
        ]

    def __str__(self):
        return f"{self.title} — {self.artist}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.artist.stage_name}-{self.title}")
        super().save(*args, **kwargs)


class Download(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name="downloads")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Download: {self.song} ({self.user or self.ip_address})"


class Comment(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Comment by {self.user} on {self.song}"


class Like(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name="likes")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("song", "user")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} liked {self.song}"
