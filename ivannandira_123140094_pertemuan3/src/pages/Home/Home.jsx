import { useState, useEffect, useMemo } from 'react';
import PropTypes from 'prop-types';
import { useBooks } from '../../context/BookContext.jsx';
import BookForm from '../../components/BookForm/BookForm.jsx';
import BookFilter from '../../components/BookFilter/BookFilter.jsx';
import BookList from '../../components/BookList/BookList.jsx';
import './Home.css';

/**
 * Halaman utama manajemen koleksi buku pribadi: tambah, edit, hapus, filter, dan cari.
 */
function Home({ pageTitle = 'Koleksi Buku Pribadi' }) {
  const { books, addBook, updateBook, deleteBook } = useBooks();

  const [searchQuery, setSearchQuery] = useState('');
  const [statusFilter, setStatusFilter] = useState('semua');
  const [editingBook, setEditingBook] = useState(null);
  const [feedbackMessage, setFeedbackMessage] = useState('');

  // Perbarui judul tab browser saat halaman Home aktif
  useEffect(() => {
    document.title = `${pageTitle} | PustakaKu`;
  }, [pageTitle]);

  // Hilangkan notifikasi feedback secara otomatis setelah 3 detik
  useEffect(() => {
    if (!feedbackMessage) {
      return undefined;
    }

    const timerId = setTimeout(() => {
      setFeedbackMessage('');
    }, 3000);

    return () => clearTimeout(timerId);
  }, [feedbackMessage]);

  const filteredBooks = useMemo(() => {
    const normalizedQuery = searchQuery.trim().toLowerCase();

    return books.filter((book) => {
      const matchesStatus = statusFilter === 'semua' || book.status === statusFilter;
      const matchesQuery =
        !normalizedQuery ||
        book.title.toLowerCase().includes(normalizedQuery) ||
        book.author.toLowerCase().includes(normalizedQuery);

      return matchesStatus && matchesQuery;
    });
  }, [books, searchQuery, statusFilter]);

  const hasActiveFilter = Boolean(searchQuery.trim()) || statusFilter !== 'semua';

  const handleFormSubmit = (formValues) => {
    if (editingBook) {
      updateBook(editingBook.id, formValues);
      setEditingBook(null);
      setFeedbackMessage(`Data buku "${formValues.title}" berhasil diperbarui.`);
    } else {
      addBook(formValues);
      setFeedbackMessage(`Buku "${formValues.title}" ditambahkan ke koleksi.`);
    }
  };

  const handleEditSelect = (book) => {
    setEditingBook(book);
  };

  const handleDeleteBook = (id) => {
    const targetBook = books.find((book) => book.id === id);
    deleteBook(id);

    // Keluar dari mode edit jika buku yang sedang diedit ikut dihapus
    if (editingBook && editingBook.id === id) {
      setEditingBook(null);
    }

    if (targetBook) {
      setFeedbackMessage(`Buku "${targetBook.title}" dihapus dari koleksi.`);
    }
  };

  return (
    <div className="home-page">
      <div className="home-heading">
        <div>
          <h1 className="home-title">{pageTitle}</h1>
          <p className="home-description">
            Kelola buku yang sudah kamu miliki, sedang dibaca, dan daftar ingin dibeli.
          </p>
        </div>

        {feedbackMessage && (
          <div className="feedback-banner" role="status" aria-live="polite">
            {feedbackMessage}
          </div>
        )}
      </div>

      <div className="home-layout">
        <aside className="home-sidebar">
          <BookForm
            onSubmit={handleFormSubmit}
            editingBook={editingBook}
            onCancelEdit={() => setEditingBook(null)}
          />
        </aside>

        <section className="home-content" aria-label="Daftar koleksi buku">
          <BookFilter
            searchQuery={searchQuery}
            onSearchChange={setSearchQuery}
            statusFilter={statusFilter}
            onStatusChange={setStatusFilter}
            totalShown={filteredBooks.length}
            totalBooks={books.length}
          />

          <BookList
            books={filteredBooks}
            hasActiveFilter={hasActiveFilter}
            onEdit={handleEditSelect}
            onDelete={handleDeleteBook}
          />
        </section>
      </div>
    </div>
  );
}

Home.propTypes = {
  pageTitle: PropTypes.string,
};

export default Home;

