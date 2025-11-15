import { useMemo } from 'react';
import RecipeCard from '../components/RecipeCard.jsx';

export default function ResultsPage({ items, sort, tagFilter }) {
  const filtered = useMemo(() => {
    let arr = [...items];
    if (tagFilter.size) {
      arr = arr.filter(r => (r.tags || []).some(t => tagFilter.has(t)));
    }
    if (sort === 'asc') {
      arr.sort((a,b)=>(a.cookTimeMinutes??1e9)-(b.cookTimeMinutes??1e9));
    } else if (sort === 'desc') {
      arr.sort((a,b)=>(b.cookTimeMinutes??-1)-(a.cookTimeMinutes??-1));
    }
    return arr;
  }, [items, sort, tagFilter]);

  return (
    <section className="grid">
      {filtered.map(r => <RecipeCard key={r.id} r={r} />)}
    </section>
  );
}