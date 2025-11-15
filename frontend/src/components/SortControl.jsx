// Sorting by Ascending / Descending
export default function SortControl({ sort, setSort }) {
    return (
      <div className="sort">
        <label>Sort by cook time: </label>
        <select value={sort} onChange={(e)=>setSort(e.target.value)}>
          <option value="none">None</option>
          <option value="asc">Minimum</option>
          <option value="desc">Maximum</option>
        </select>
      </div>
    );
  }  