import { render, screen, fireEvent } from '@testing-library/react';
import { describe, test, expect, vi, beforeEach } from 'vitest';
import BookForm from './BookForm.jsx';

describe('BookForm', () => {
  const mockOnSubmit = vi.fn();
  const mockOnCancelEdit = vi.fn();

  beforeEach(() => {
    vi.clearAllMocks();
  });

  test('menampilkan pesan error validasi saat submit dengan input kosong', () => {
    render(<BookForm onSubmit={mockOnSubmit} />);

    fireEvent.click(screen.getByRole('button', { name: /tambah buku/i }));

    expect(screen.getByText(/judul buku wajib diisi/i)).toBeInTheDocument();
    expect(screen.getByText(/nama penulis wajib diisi/i)).toBeInTheDocument();
    expect(screen.getAllByRole('alert')).toHaveLength(2);
    expect(mockOnSubmit).not.toHaveBeenCalled();
  });

  test('memanggil onSubmit dengan data yang di-trim dan mereset form saat input valid', () => {
    render(<BookForm onSubmit={mockOnSubmit} />);

    const titleInput = screen.getByLabelText(/judul buku/i);
    const authorInput = screen.getByLabelText(/nama penulis/i);
    const statusSelect = screen.getByLabelText(/status buku/i);

    fireEvent.change(titleInput, { target: { value: '  Filosofi Teras  ' } });
    fireEvent.change(authorInput, { target: { value: '  Henry Manampiring  ' } });
    fireEvent.change(statusSelect, { target: { value: 'baca' } });

    fireEvent.click(screen.getByRole('button', { name: /tambah buku/i }));

    expect(mockOnSubmit).toHaveBeenCalledTimes(1);
    expect(mockOnSubmit).toHaveBeenCalledWith({
      title: 'Filosofi Teras',
      author: 'Henry Manampiring',
      status: 'baca',
    });

    expect(titleInput).toHaveValue('');
    expect(authorInput).toHaveValue('');
    expect(statusSelect).toHaveValue('milik');
  });

  test('mengisi form saat mode edit dan memanggil onCancelEdit ketika klik Batal', () => {
    const editingBook = {
      id: 'book-99',
      title: 'Laskar Pelangi',
      author: 'Andrea Hirata',
      status: 'milik',
    };

    render(
      <BookForm
        onSubmit={mockOnSubmit}
        editingBook={editingBook}
        onCancelEdit={mockOnCancelEdit}
      />
    );

    expect(screen.getByLabelText(/judul buku/i)).toHaveValue('Laskar Pelangi');
    expect(screen.getByLabelText(/nama penulis/i)).toHaveValue('Andrea Hirata');
    expect(screen.getByRole('button', { name: /simpan perubahan/i })).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /batal/i }));
    expect(mockOnCancelEdit).toHaveBeenCalledTimes(1);
  });
});

