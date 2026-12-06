import PropTypes from 'prop-types';
import { bookPropType } from '../../context/BookContext.jsx';
import BookItem from './BookItem.jsx';
import './BookList.css';

/**
 * Menampilkan daftar kartu buku atau empty state yang sesuai kondisi filter.
 */
function BookList({ books, hasActiveFilter = false, onEdit, onDelete }) {
  if (books.length === 0) {
    return (
      <div className="book-empty-state" role="status">
        <p className="empty-state-title">
          {hasActiveFilter
            ? 'Tidak ada buku yang cocok dengan pencarian atau filter saat ini.'
            : 'Belum ada buku di koleksi.'}
        </p>
        <p className="empty-state-subtitle">
          {hasActiveFilter
            ? 'Coba ubah kata kunci pencarian atau pilih filter status lain.'
            : 'Tambahkan buku pertama melalui formulir di samping.'}
        </p>
      </div>
    );
  }

  return (
    <div className="book-list-grid">
      {books.map((book) => (
        <BookItem
          key={book.id}
          book={book}
          onEdit={onEdit}
          onDelete={onDelete}
        />
      ))}
    </div>
  );
}

BookList.propTypes = {
  books: PropTypes.arrayOf(bookPropType).isRequired,
  hasActiveFilter: PropTypes.bool,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};

export default BookList;

