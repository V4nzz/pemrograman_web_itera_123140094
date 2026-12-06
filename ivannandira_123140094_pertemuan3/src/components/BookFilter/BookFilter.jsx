import PropTypes from 'prop-types';
import './BookFilter.css';

const FILTER_OPTIONS = [
  { value: 'semua', label: 'Semua' },
  { value: 'milik', label: 'Dimiliki' },
  { value: 'baca', label: 'Sedang Dibaca' },
  { value: 'beli', label: 'Ingin Dibeli' },
];

/**
 * Komponen pencarian buku (judul/penulis) dan filter berdasarkan status koleksi.
 */
function BookFilter({
  searchQuery,
  onSearchChange,
  statusFilter,
  onStatusChange,
  totalShown,
  totalBooks,
}) {
  const hasActiveFilter = Boolean(searchQuery.trim()) || statusFilter !== 'semua';

  const handleReset = () => {
    onSearchChange('');
    onStatusChange('semua');
  };

  return (
    <section className="book-filter-card" aria-label="Pencarian dan filter buku">
      <div className="filter-search-row">
        <div className="search-field-wrapper">
          <label htmlFor="book-search" className="sr-only">
            Cari buku berdasarkan judul atau penulis
          </label>
          <input
            id="book-search"
            type="search"
            value={searchQuery}
            onChange={(event) => onSearchChange(event.target.value)}
            placeholder="Cari berdasarkan judul atau penulis..."
            className="search-input"
          />
        </div>

        {hasActiveFilter && (
          <button type="button" className="filter-reset-btn" onClick={handleReset}>
            Reset
          </button>
        )}
      </div>

      <div className="filter-bottom-row">
        <div className="filter-pills" role="group" aria-label="Filter status buku">
          {FILTER_OPTIONS.map((option) => {
            const isSelected = statusFilter === option.value;
            return (
              <button
                key={option.value}
                type="button"
                aria-pressed={isSelected}
                onClick={() => onStatusChange(option.value)}
                className={`filter-pill${isSelected ? ' filter-pill--active' : ''}`}
              >
                {option.label}
              </button>
            );
          })}
        </div>

        <p className="filter-summary">
          Menampilkan <strong>{totalShown}</strong> dari <strong>{totalBooks}</strong> buku
        </p>
      </div>
    </section>
  );
}

BookFilter.propTypes = {
  searchQuery: PropTypes.string.isRequired,
  onSearchChange: PropTypes.func.isRequired,
  statusFilter: PropTypes.oneOf(['semua', 'milik', 'baca', 'beli']).isRequired,
  onStatusChange: PropTypes.func.isRequired,
  totalShown: PropTypes.number.isRequired,
  totalBooks: PropTypes.number.isRequired,
};

export default BookFilter;

