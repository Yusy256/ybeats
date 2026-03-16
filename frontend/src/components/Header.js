import React from "react";
import { Link, useNavigate } from "react-router-dom";

export default function Header() {
  const navigate = useNavigate();

  const handleSearch = (event) => {
    event.preventDefault();
    const query = event.target.elements.q?.value?.trim();
    if (query) {
      navigate(`/search?q=${encodeURIComponent(query)}`);
    }
  };

  return (
    <header className="site-header">
      <div className="container">
        <Link to="/" className="logo">
          yusybeats
        </Link>
        <form className="search" onSubmit={handleSearch}>
          <input name="q" type="search" placeholder="Search songs or artists" />
          <button type="submit">Search</button>
        </form>
      </div>
    </header>
  );
}
