-- PostgreSQL schema for yusybeats

CREATE TABLE users_user (
    id serial PRIMARY KEY,
    password varchar(128) NOT NULL,
    last_login timestamp with time zone NULL,
    is_superuser boolean NOT NULL,
    username varchar(150) NOT NULL UNIQUE,
    first_name varchar(150) NOT NULL,
    last_name varchar(150) NOT NULL,
    email varchar(254) NOT NULL UNIQUE,
    is_staff boolean NOT NULL,
    is_active boolean NOT NULL,
    date_joined timestamp with time zone NOT NULL,
    display_name varchar(120) NULL,
    bio text NULL,
    avatar varchar(100) NULL
);

CREATE TABLE apps_music_genre (
    id serial PRIMARY KEY,
    name varchar(80) NOT NULL UNIQUE,
    slug varchar(100) NOT NULL UNIQUE
);

CREATE TABLE apps_music_artist (
    id serial PRIMARY KEY,
    user_id integer NOT NULL UNIQUE REFERENCES users_user(id) ON DELETE CASCADE,
    stage_name varchar(120) NOT NULL,
    bio text NULL,
    profile_image varchar(100) NULL,
    slug varchar(150) NOT NULL UNIQUE
);

CREATE TABLE apps_music_album (
    id serial PRIMARY KEY,
    title varchar(255) NOT NULL,
    artist_id integer NOT NULL REFERENCES apps_music_artist(id) ON DELETE CASCADE,
    cover_image varchar(100) NULL,
    release_date date NULL,
    description text NULL,
    slug varchar(200) NOT NULL UNIQUE
);

CREATE TABLE apps_music_song (
    id serial PRIMARY KEY,
    title varchar(255) NOT NULL,
    artist_id integer NOT NULL REFERENCES apps_music_artist(id) ON DELETE CASCADE,
    album_id integer NULL REFERENCES apps_music_album(id) ON DELETE SET NULL,
    audio_file varchar(100) NOT NULL,
    cover_image varchar(100) NULL,
    duration_seconds integer NULL,
    release_date date NULL,
    slug varchar(200) NOT NULL UNIQUE,
    is_published boolean NOT NULL DEFAULT true,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    play_count bigint NOT NULL DEFAULT 0
);

CREATE TABLE apps_music_song_genres (
    id serial PRIMARY KEY,
    song_id integer NOT NULL REFERENCES apps_music_song(id) ON DELETE CASCADE,
    genre_id integer NOT NULL REFERENCES apps_music_genre(id) ON DELETE CASCADE,
    UNIQUE (song_id, genre_id)
);

CREATE TABLE apps_music_download (
    id serial PRIMARY KEY,
    song_id integer NOT NULL REFERENCES apps_music_song(id) ON DELETE CASCADE,
    user_id integer NULL REFERENCES users_user(id) ON DELETE SET NULL,
    ip_address inet NULL,
    created_at timestamp with time zone NOT NULL
);

CREATE TABLE apps_music_comment (
    id serial PRIMARY KEY,
    song_id integer NOT NULL REFERENCES apps_music_song(id) ON DELETE CASCADE,
    user_id integer NOT NULL REFERENCES users_user(id) ON DELETE CASCADE,
    content text NOT NULL,
    parent_id integer NULL REFERENCES apps_music_comment(id) ON DELETE CASCADE,
    created_at timestamp with time zone NOT NULL
);

CREATE TABLE apps_music_like (
    id serial PRIMARY KEY,
    song_id integer NOT NULL REFERENCES apps_music_song(id) ON DELETE CASCADE,
    user_id integer NOT NULL REFERENCES users_user(id) ON DELETE CASCADE,
    created_at timestamp with time zone NOT NULL,
    UNIQUE (song_id, user_id)
);
