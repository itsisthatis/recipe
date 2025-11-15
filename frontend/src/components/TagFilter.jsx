// Filter search
export default function TagFilter({ allTags, selected, setSelected }) {
    const toggle = (t) => {
      const next = new Set(selected);
      next.has(t) ? next.delete(t) : next.add(t);
      setSelected(next);
    };
    return (
      <div className="tags">
        {[...allTags].sort().map(t => (
          <button
            key={t}
            className={selected.has(t) ? 'tag active' : 'tag'}
            onClick={()=>toggle(t)}
          >{t}</button>
        ))}
      </div>
    );
  }  