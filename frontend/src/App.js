import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import { Helmet } from "react-helmet";

import HomePage from "./pages/HomePage";
import ArtistPage from "./pages/ArtistPage";
import SongPage from "./pages/SongPage";
import SearchPage from "./pages/SearchPage";
import Header from "./components/Header";

function App() {
  return (
    <>
      <Helmet>
        <title>YusyBeats</title>
        <meta name="description" content="Stream and download music from your favorite artists." />
      </Helmet>
      <Header />
      <main>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/artists/:slug" element={<ArtistPage />} />
          <Route path="/songs/:slug" element={<SongPage />} />
          <Route path="/search" element={<SearchPage />} />
          <Route path="*" element={<Navigate replace to="/" />} />
        </Routes>
      </main>
    </>
  );
}

export default App;
