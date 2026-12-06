import { useEffect } from 'react';
import PropTypes from 'prop-types';
import { Link } from 'react-router-dom';
import { useBooks } from '../../context/BookContext.jsx';
import { useBookStats } from '../../hooks/useBookStats.js';
import './Stats.css';

/**
 * Halaman statistik koleksi buku menggunakan custom hook useBookStats.
 */
function Stats({ pageTitle = 'Statistik Koleksi Buku' }) {
  const { books } = useBooks();
  const {
    total,
    owned,
    reading,
    wishlist,
    ownedPercent,
    readingPercent,
    wishlistPercent,
    currentlyReading,
  } = useBookStats(books);

  // Sinkronkan judul dokumen saat masuk ke halaman Statistik
  useEffect(() => {
    document.title = `${pageTitle} | PustakaKu`;
  }, [pageTitle]);

  const distributionRows = [
    { key: 'milik', label: 'Dimiliki', count: owned, percent: ownedPercent },
    { key: 'baca', label: 'Sedang Dibaca', count: reading, percent: readingPercent },
    { key: 'beli', label: 'Ingin Dibeli', count: wishlist, percent: wishlistPercent },
  ];

  return (
    <div className="stats-page">
      <div className="stats-header">
        <div>
          <h1 className="stats-title">{pageTitle}</h1>
          <p className="stats-description">
            Ringkasan progres bacaan dan komposisi koleksi buku pribadimu.
          </p>
        </div>
        <Link to="/" className="stats-back-link">
          Kelola Koleksi
        </Link>
      </div>

      <section className="stats-cards-grid" aria-label="Ringkasan jumlah buku">
        <article className="stat-card">
          <span className="stat-label">Total Buku</span>
          <strong className="stat-value" data-testid="stat-total">
            {total}
          </strong>
          <span className="stat-hint">Tersimpan di localStorage</span>
        </article>

        <article className="stat-card stat-card--milik">
          <span className="stat-label">Dimiliki</span>
          <strong className="stat-value" data-testid="stat-owned">
            {owned}
          </strong>
          <span className="stat-hint">{ownedPercent}% dari koleksi</span>
        </article>

        <article className="stat-card stat-card--baca">
          <span className="stat-label">Sedang Dibaca</span>
          <strong className="stat-value" data-testid="stat-reading">
            {reading}
          </strong>
          <span className="stat-hint">{readingPercent}% dari koleksi</span>
        </article>

        <article className="stat-card stat-card--beli">
          <span className="stat-label">Ingin Dibeli</span>
          <strong className="stat-value" data-testid="stat-wishlist">
            {wishlist}
          </strong>
          <span className="stat-hint">{wishlistPercent}% dari koleksi</span>
        </article>
      </section>

      <div className="stats-detail-grid">
        <section className="stats-panel" aria-labelledby="distribusi-heading">
          <h2 id="distribusi-heading" className="panel-title">
            Distribusi Status Koleksi
          </h2>
          <div className="progress-list">
            {distributionRows.map((row) => (
              <div key={row.key} className="progress-item">
                <div className="progress-meta">
                  <span className="progress-name">{row.label}</span>
                  <span className="progress-numbers">
                    {row.count} buku ({row.percent}%)
                  </span>
                </div>
                <div className="progress-track" aria-hidden="true">
                  <div
                    className={`progress-fill progress-fill--${row.key}`}
                    style={{ width: `${row.percent}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </section>

        <section className="stats-panel" aria-labelledby="sedang-dibaca-heading">
          <h2 id="sedang-dibaca-heading" className="panel-title">
            Daftar Sedang Dibaca
          </h2>
          {currentlyReading.length === 0 ? (
            <p className="panel-empty">
              Belum ada buku dengan status Sedang Dibaca saat ini.
            </p>
          ) : (
            <ul className="reading-list">
              {currentlyReading.map((book) => (
                <li key={book.id} className="reading-item">
                  <span className="reading-book-title">{book.title}</span>
                  <span className="reading-book-author">{book.author}</span>
                </li>
              ))}
            </ul>
          )}
        </section>
      </div>
    </div>
  );
}

Stats.propTypes = {
  pageTitle: PropTypes.string,
};

export default Stats;

