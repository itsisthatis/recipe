import { useState } from 'react';

export default function SearchBar({ onSearch }) {
  const [q, setQ] = useState('');

  const submit = (e) => {
    e.preventDefault();
    const s = q.trim();
    if (s.length < 3) return;
    onSearch(s);
  };

  return (
    <form onSubmit={submit} className="searchbar">
      <input
        type="text"
        placeholder="Search recipes (name or cuisine)"
        value={q}
        onChange={(e) => setQ(e.target.value)}
        aria-label="Search"
      />
      <button type="submit" aria-label="Search">🔍</button>
    </form>
  );
}