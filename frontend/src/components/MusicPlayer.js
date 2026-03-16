import React, { useEffect, useRef, useState } from "react";

export default function MusicPlayer({ src, title, artist, cover, onPlay }) {
  const audioRef = useRef(null);
  const [playing, setPlaying] = useState(false);

  useEffect(() => {
    if (!audioRef.current) return;
    if (!src) {
      audioRef.current.pause();
      setPlaying(false);
    }
  }, [src]);

  const toggle = () => {
    if (!audioRef.current) return;
    if (playing) {
      audioRef.current.pause();
      setPlaying(false);
    } else {
      audioRef.current.play();
      setPlaying(true);
      if (onPlay) onPlay();
    }
  };

  return (
    <div className="music-player">
      {cover && <img className="cover" src={cover} alt={title} />}
      <div className="info">
        <p className="title">{title}</p>
        <p className="artist">{artist}</p>
      </div>
      <button onClick={toggle} className="play-button">
        {playing ? "Pause" : "Play"}
      </button>
      <audio ref={audioRef} src={src} preload="metadata" />
    </div>
  );
}
