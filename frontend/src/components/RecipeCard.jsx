export default function RecipeCard({ r }) {
    return (
      <article className="card">
        {r.image && <img loading="lazy" alt={r.name} src={r.image} />}
        <h3>{r.name}</h3>
        <p><strong>Cuisine:</strong> {r.cuisine || '—'}</p>
        <p><strong>Cook:</strong> {r.cookTimeMinutes ?? '—'} min &nbsp; • &nbsp;
           <strong>Servings:</strong> {r.servings ?? '—'}</p>
        <div className="chips">
          {(r.tags || []).slice(0,6).map(t => <span className="chip" key={t}>{t}</span>)}
        </div>
        {r.instructions && (
        <div className="instructions">
          <h4>Instructions:</h4>
          <ol>
            {r.instructions.map((step, i) => (
              <li key={i}>{step}</li>
            ))}
          </ol>
        </div>
      )}
      </article>
    );
  }  