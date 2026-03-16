import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { Helmet } from "react-helmet";
import api from "../api";
import MusicPlayer from "../components/MusicPlayer";

export default function SongPage() {
  const { slug } = useParams();
  const [song, setSong] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    setLoading(true);
    api
      .get(`/songs/${slug}/`)
      .then((res) => setSong(res.data))
      .catch((err) => setError(err))
      .finally(() => setLoading(false));
  }, [slug]);

  const handleDownload = () => {
    if (!song) return;
    api.post(`/songs/${song.slug}/download/`).finally(() => {
      // optionally update state
    });
    window.open(song.audio_file, "_blank");
  };

  const handlePlay = () => {
    if (!song) return;
    api.post(`/songs/${song.slug}/play/`).catch(() => {});
  };

  if (loading) return <p>Loading song...</p>;
  if (error || !song) return <p>Song not found.</p>;

  return (
    <section className="page song">
      <Helmet>
        <title>{song.title} — {song.artist?.stage_name} | yusybeats</title>
        <meta name="description" content={`Listen to ${song.title} by ${song.artist?.stage_name}.`} />
      </Helmet>
      <h1>{song.title}</h1>
      <p>
        <strong>Artist:</strong> {song.artist?.stage_name}
      </p>
      <p>
        <strong>Album:</strong> {song.album?.title || "Single"}
      </p>
      <MusicPlayer
        src={song.audio_file}
        title={song.title}
        artist={song.artist?.stage_name}
        cover={song.cover_image || song.album?.cover_image}
        onPlay={handlePlay}
      />
      <div className="actions">
        <button onClick={handleDownload}>Download</button>
      </div>
      <section className="stats">
        <p>Plays: {song.play_count}</p>
        <p>Downloads: {song.downloads_count}</p>
      </section>
      <section className="comments">
        <h2>Comments</h2>
        {song.comments && song.comments.length ? (
          song.comments.map((comment) => (
            <div key={comment.id} className="comment">
              <p className="author">{comment.user}</p>
              <p>{comment.content}</p>
            </div>
          ))
        ) : (
          <p>No comments yet.</p>
        )}
      </section>
    </section>
  );
}
