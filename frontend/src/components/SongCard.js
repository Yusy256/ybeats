import React from "react";
import { Link } from "react-router-dom";

export default function SongCard({ song }) {
  return (
    <article className="song-card">
      <Link to={`/songs/${song.slug}`}>
        {song.cover_image ? (
          <img src={song.cover_image} alt={song.title} />
        ) : (
          <div className="cover-placeholder">No cover</div>
        )}
      </Link>
      <div className="details">
        <Link to={`/songs/${song.slug}`} className="title">
          {song.title}
        </Link>
        <Link to={`/artists/${song.artist.slug}`} className="artist">
          {song.artist.stage_name}
        </Link>
      </div>
    </article>
  );
}
