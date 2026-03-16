import React, { useEffect, useState } from "react";
import api from "../api";
import SongCard from "../components/SongCard";

export default function HomePage() {
  const [trending, setTrending] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .get("/songs/trending/")
      .then((res) => setTrending(res.data))
      .finally(() => setLoading(false));
  }, []);

  return (
    <section className="page home">
      <h1>Trending Tracks</h1>
      {loading ? (
        <p>Loading...</p>
      ) : (
        <div className="grid">
          {trending.map((song) => (
            <SongCard key={song.id} song={song} />
          ))}
        </div>
      )}
    </section>
  );
}
