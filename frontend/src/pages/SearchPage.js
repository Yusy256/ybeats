import React, { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";
import api from "../api";
import SongCard from "../components/SongCard";

function useQuery() {
  return new URLSearchParams(useLocation().search);
}

export default function SearchPage() {
  const query = useQuery().get("q") || "";
  const [results, setResults] = useState({ songs: [], artists: [] });
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!query) return;
    setLoading(true);
    api
      .get(`/search/?q=${encodeURIComponent(query)}`)
      .then((res) => setResults(res.data))
      .finally(() => setLoading(false));
  }, [query]);

  return (
    <section className="page search">
      <h1>Search results for "{query}"</h1>
      {loading ? (
        <p>Loading…</p>
      ) : (
        <>
          <section>
            <h2>Songs</h2>
            <div className="grid">
              {results.songs.map((song) => (
                <SongCard key={song.id} song={song} />
              ))}
              {!results.songs.length && <p>No songs found.</p>}
            </div>
          </section>

          <section>
            <h2>Artists</h2>
            <ul>
              {results.artists.map((artist) => (
                <li key={artist.id}>{artist.stage_name}</li>
              ))}
              {!results.artists.length && <p>No artists found.</p>}
            </ul>
          </section>
        </>
      )}
    </section>
  );
}
