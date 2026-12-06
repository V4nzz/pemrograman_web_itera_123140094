import { useState, useEffect } from 'react';
import PropTypes from 'prop-types';
import { bookPropType } from '../../context/BookContext.jsx';
import './BookForm.css';

const VALID_STATUSES = ['milik', 'baca', 'beli'];

/**
 * Formulir controlled component untuk menambah buku baru maupun mengedit buku yang dipilih.
 */
function BookForm({ onSubmit, editingBook = null, onCancelEdit }) {
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [status, setStatus] = useState('milik');
  const [errors, setErrors] = useState({});

  const isEditMode = Boolean(editingBook);

  // Sinkronkan field form setiap kali target buku yang diedit berubah
  useEffect(() => {
    if (editingBook) {
      setTitle(editingBook.title);
      setAuthor(editingBook.author);
      setStatus(editingBook.status);
    } else {
      setTitle('');
      setAuthor('');
      setStatus('milik');
    }
    setErrors({});
  }, [editingBook]);

  // Validasi input wajib sebelum mengirim data ke state global
  const validateForm = () => {
    const nextErrors = {};

    if (!title.trim()) {
      nextErrors.title = 'Judul buku wajib diisi.';
    } else if (title.trim().length < 2) {
      nextErrors.title = 'Judul buku minimal 2 karakter.';
    }

    if (!author.trim()) {
      nextErrors.author = 'Nama penulis wajib diisi.';
    } else if (author.trim().length < 2) {
      nextErrors.author = 'Nama penulis minimal 2 karakter.';
    }

    if (!VALID_STATUSES.includes(status)) {
      nextErrors.status = 'Pilih status buku yang valid.';
    }

    return nextErrors;
  };

  const handleSubmit = (event) => {
    event.preventDefault();

    const validationErrors = validateForm();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    onSubmit({
      title: title.trim(),
      author: author.trim(),
      status,
    });

    if (!isEditMode) {
      setTitle('');
      setAuthor('');
      setStatus('milik');
    }
    setErrors({});
  };

  const handleTitleChange = (event) => {
    setTitle(event.target.value);
    if (errors.title) {
      setErrors((prev) => ({ ...prev, title: '' }));
    }
  };

  const handleAuthorChange = (event) => {
    setAuthor(event.target.value);
    if (errors.author) {
      setErrors((prev) => ({ ...prev, author: '' }));
    }
  };

  const handleStatusChange = (event) => {
    setStatus(event.target.value);
    if (errors.status) {
      setErrors((prev) => ({ ...prev, status: '' }));
    }
  };

  return (
    <section className="book-form-card" aria-labelledby="book-form-heading">
      <div className="book-form-header">
        <h2 id="book-form-heading" className="book-form-title">
          {isEditMode ? 'Edit Data Buku' : 'Tambah Buku Baru'}
        </h2>
        <p className="book-form-subtitle">
          {isEditMode
            ? 'Perbarui informasi judul, penulis, atau status buku.'
            : 'Catat buku yang kamu miliki, sedang dibaca, atau ingin dibeli.'}
        </p>
      </div>

      <form onSubmit={handleSubmit} className="book-form" noValidate>
        <div className="form-group">
          <label htmlFor="book-title" className="form-label">
            Judul Buku <span className="required-mark">*</span>
          </label>
          <input
            id="book-title"
            name="title"
            type="text"
            value={title}
            onChange={handleTitleChange}
            placeholder="Contoh: Filosofi Teras"
            className={`form-input${errors.title ? ' input-error' : ''}`}
            aria-invalid={Boolean(errors.title)}
            aria-describedby={errors.title ? 'book-title-error' : undefined}
          />
          {errors.title && (
            <span id="book-title-error" role="alert" className="field-error">
              {errors.title}
            </span>
          )}
        </div>

        <div className="form-group">
          <label htmlFor="book-author" className="form-label">
            Nama Penulis <span className="required-mark">*</span>
          </label>
          <input
            id="book-author"
            name="author"
            type="text"
            value={author}
            onChange={handleAuthorChange}
            placeholder="Contoh: Henry Manampiring"
            className={`form-input${errors.author ? ' input-error' : ''}`}
            aria-invalid={Boolean(errors.author)}
            aria-describedby={errors.author ? 'book-author-error' : undefined}
          />
          {errors.author && (
            <span id="book-author-error" role="alert" className="field-error">
              {errors.author}
            </span>
          )}
        </div>

        <div className="form-group">
          <label htmlFor="book-status" className="form-label">
            Status Buku
          </label>
          <select
            id="book-status"
            name="status"
            value={status}
            onChange={handleStatusChange}
            className={`form-select${errors.status ? ' input-error' : ''}`}
            aria-invalid={Boolean(errors.status)}
          >
            <option value="milik">Dimiliki</option>
            <option value="baca">Sedang Dibaca</option>
            <option value="beli">Ingin Dibeli</option>
          </select>
          {errors.status && (
            <span role="alert" className="field-error">
              {errors.status}
            </span>
          )}
        </div>

        <div className="form-actions">
          <button type="submit" className="btn-primary">
            {isEditMode ? 'Simpan Perubahan' : 'Tambah Buku'}
          </button>
          {isEditMode && onCancelEdit && (
            <button type="button" className="btn-secondary" onClick={onCancelEdit}>
              Batal
            </button>
          )}
        </div>
      </form>
    </section>
  );
}

BookForm.propTypes = {
  onSubmit: PropTypes.func.isRequired,
  editingBook: bookPropType,
  onCancelEdit: PropTypes.func,
};

export default BookForm;

