import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api";
import SongCard from "../components/SongCard";

export default function ArtistPage() {
  const { slug } = useParams();
  const [artist, setArtist] = useState(null);
  const [songs, setSongs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    Promise.all([
      api.get(`/artists/${slug}/`),
      api.get(`/songs/?artist=${slug}`),
    ])
      .then(([artistRes, songsRes]) => {
        setArtist(artistRes.data);
        setSongs(songsRes.data.results || []);
      })
      .finally(() => setLoading(false));
  }, [slug]);

  if (loading) return <p>Loading artist...</p>;
  if (!artist) return <p>Artist not found</p>;

  return (
    <section className="page artist">
      <header className="artist-header">
        {artist.profile_image && (
          <img src={artist.profile_image} alt={artist.stage_name} />
        )}
        <div>
          <h1>{artist.stage_name}</h1>
          <p>{artist.bio}</p>
        </div>
      </header>

      <h2>Tracks</h2>
      <div className="grid">
        {songs.map((song) => (
          <SongCard key={song.id} song={song} />
        ))}
      </div>
    </section>
  );
}
