import { useEffect, useMemo, useState, lazy, Suspense } from 'react';
import SearchBar from './components/SearchBar.jsx';
import SortControl from './components/SortControl.jsx';
import TagFilter from './components/TagFilter.jsx';
import { searchRecipes, loadAll } from './api.js';

const ResultsPage = lazy(()=>import('./pages/ResultsPage.jsx'));

export default function App() {
  const [items, setItems] = useState([]);
  const [sort, setSort] = useState('none');
  const [selectedTags, setSelectedTags] = useState(new Set());
  const [loading, setLoading] = useState(false);
  const [notice, setNotice] = useState('');

  const allTags = useMemo(() => {
    const s = new Set();
    items.forEach(r => (r.tags||[]).forEach(t => s.add(t)));
    return s;
  }, [items]);

  useEffect(() => {
    // try loading dataset once on first visit so users can search immediately
    loadAll().catch(()=>{}); // best-effort
  }, []);

  const onSearch = async (q) => {
    try {
      setLoading(true);
      setNotice('');
      const res = await searchRecipes(q, 500);
      setItems(res.items || []);
      if ((res.items||[]).length === 0) setNotice('No results. Try a different query.');
    } catch (e) {
      setNotice('Search failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main>
      <h1 className="hero">Find your next recipe</h1>
      <SearchBar onSearch={onSearch} />
      <div className="controls">
        <SortControl sort={sort} setSort={setSort} />
        <TagFilter allTags={allTags} selected={selectedTags} setSelected={setSelectedTags} />
      </div>
      {loading && <p>Loading…</p>}
      {notice && <p role="alert">{notice}</p>}
      <Suspense fallback={<p>Preparing results…</p>}>
        <ResultsPage items={items} sort={sort} tagFilter={selectedTags} />
      </Suspense>
    </main>
  );
}