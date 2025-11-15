from sqlalchemy import text
from sqlalchemy.orm import Session
from typing import Tuple

def fts_search(db: Session, query: str, offset: int = 0, limit: int = 50) -> Tuple[int, list[int]]:
    # Use FTS5 MATCH on name and cuisine, Tokenize query safely
    q = " ".join(w for w in query.strip().split() if w)
    if not q:
        return 0, []
    # Count
    total = db.execute(
        text("SELECT count(*) FROM recipes_fts WHERE recipes_fts MATCH :q"),
        {"q": q}
    ).scalar_one()
    # Rowids map to recipe ids
    rows = db.execute(
        text("SELECT rowid FROM recipes_fts WHERE recipes_fts MATCH :q LIMIT :limit OFFSET :offset"),
        {"q": q, "limit": limit, "offset": offset}
    ).fetchall()
    ids = [r[0] for r in rows]
    return total, ids