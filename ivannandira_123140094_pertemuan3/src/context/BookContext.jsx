import { createContext, useContext } from 'react';
import PropTypes from 'prop-types';
import { useLocalStorage } from '../hooks/useLocalStorage.js';

export const STORAGE_KEY = 'pustakaku_books';

export const BOOK_STATUS_LABELS = {
  milik: 'Dimiliki',
  baca: 'Sedang Dibaca',
  beli: 'Ingin Dibeli',
};

export const DEFAULT_BOOKS = [
  {
    id: 'book-1',
    title: 'Clean Code',
    author: 'Robert C. Martin',
    status: 'milik',
  },
  {
    id: 'book-2',
    title: 'Atomic Habits',
    author: 'James Clear',
    status: 'baca',
  },
  {
    id: 'book-3',
    title: 'The Pragmatic Programmer',
    author: 'David Thomas & Andrew Hunt',
    status: 'beli',
  },
];

// Shape PropTypes yang dapat dipakai ulang oleh seluruh komponen buku
export const bookPropType = PropTypes.shape({
  id: PropTypes.string.isRequired,
  title: PropTypes.string.isRequired,
  author: PropTypes.string.isRequired,
  status: PropTypes.oneOf(['milik', 'baca', 'beli']).isRequired,
});

const BookContext = createContext(null);

/**
 * Provider Context API untuk mengelola state koleksi buku secara global dan persisten.
 */
export function BookProvider({ children, initialBooks = DEFAULT_BOOKS }) {
  const [books, setBooks] = useLocalStorage(STORAGE_KEY, initialBooks);

  // Tambah buku baru secara immutable ke urutan teratas
  const addBook = ({ title, author, status }) => {
    const newBook = {
      id: `${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
      title: title.trim(),
      author: author.trim(),
      status,
    };

    setBooks((prevBooks) => [newBook, ...prevBooks]);
  };

  // Perbarui data buku tertentu tanpa memutasi array state secara langsung
  const updateBook = (id, { title, author, status }) => {
    setBooks((prevBooks) =>
      prevBooks.map((book) =>
        book.id === id
          ? {
              ...book,
              title: title.trim(),
              author: author.trim(),
              status,
            }
          : book
      )
    );
  };

  // Hapus buku berdasarkan id secara immutable
  const deleteBook = (id) => {
    setBooks((prevBooks) => prevBooks.filter((book) => book.id !== id));
  };

  return (
    <BookContext.Provider
      value={{
        books,
        addBook,
        updateBook,
        deleteBook,
      }}
    >
      {children}
    </BookContext.Provider>
  );
}

BookProvider.propTypes = {
  children: PropTypes.node.isRequired,
  initialBooks: PropTypes.arrayOf(bookPropType),
};

/**
 * Custom consumer hook untuk mengakses BookContext dengan guard error yang jelas.
 */
export function useBooks() {
  const context = useContext(BookContext);

  if (!context) {
    throw new Error('useBooks harus digunakan di dalam BookProvider');
  }

  return context;
}

