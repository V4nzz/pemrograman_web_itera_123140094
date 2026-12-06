import PropTypes from 'prop-types';
import { BOOK_STATUS_LABELS, bookPropType } from '../../context/BookContext.jsx';

/**
 * Kartu item tunggal untuk menampilkan informasi satu buku beserta tombol Edit & Hapus.
 */
function BookItem({ book, onEdit, onDelete }) {
  const statusLabel = BOOK_STATUS_LABELS[book.status] || book.status;

  return (
    <article className="book-card">
      <div className="book-card-main">
        <span className={`status-badge status-badge--${book.status}`}>
          {statusLabel}
        </span>
        <h3 className="book-card-title">{book.title}</h3>
        <p className="book-card-author">Oleh {book.author}</p>
      </div>

      <div className="book-card-actions">
        <button
          type="button"
          className="book-btn book-btn--edit"
          onClick={() => onEdit(book)}
          aria-label={`Edit ${book.title}`}
        >
          Edit
        </button>
        <button
          type="button"
          className="book-btn book-btn--delete"
          onClick={() => onDelete(book.id)}
          aria-label={`Hapus ${book.title}`}
        >
          Hapus
        </button>
      </div>
    </article>
  );
}

BookItem.propTypes = {
  book: bookPropType.isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};

export default BookItem;

