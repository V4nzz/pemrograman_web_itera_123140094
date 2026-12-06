import { render, screen, fireEvent } from '@testing-library/react';
import { describe, test, expect, vi, beforeEach } from 'vitest';
import BookList from './BookList.jsx';

describe('BookList', () => {
  const mockOnEdit = vi.fn();
  const mockOnDelete = vi.fn();

  const sampleBooks = [
    {
      id: '1',
      title: 'Clean Code',
      author: 'Robert C. Martin',
      status: 'milik',
    },
    {
      id: '2',
      title: 'Atomic Habits',
      author: 'James Clear',
      status: 'baca',
    },
  ];

  beforeEach(() => {
    vi.clearAllMocks();
  });

  test('menampilkan empty state yang sesuai saat koleksi kosong dan saat filter tidak cocok', () => {
    const { rerender } = render(
      <BookList books={[]} hasActiveFilter={false} onEdit={mockOnEdit} onDelete={mockOnDelete} />
    );

    expect(screen.getByText(/belum ada buku di koleksi/i)).toBeInTheDocument();

    rerender(
      <BookList books={[]} hasActiveFilter={true} onEdit={mockOnEdit} onDelete={mockOnDelete} />
    );

    expect(
      screen.getByText(/tidak ada buku yang cocok dengan pencarian atau filter saat ini/i)
    ).toBeInTheDocument();
  });

  test('merender daftar buku dan memanggil callback Edit serta Hapus dengan argumen tepat', () => {
    render(
      <BookList
        books={sampleBooks}
        hasActiveFilter={false}
        onEdit={mockOnEdit}
        onDelete={mockOnDelete}
      />
    );

    expect(screen.getByText('Clean Code')).toBeInTheDocument();
    expect(screen.getByText('Oleh Robert C. Martin')).toBeInTheDocument();
    expect(screen.getByText('Dimiliki')).toBeInTheDocument();

    expect(screen.getByText('Atomic Habits')).toBeInTheDocument();
    expect(screen.getByText('Sedang Dibaca')).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: 'Edit Clean Code' }));
    expect(mockOnEdit).toHaveBeenCalledTimes(1);
    expect(mockOnEdit).toHaveBeenCalledWith(sampleBooks[0]);

    fireEvent.click(screen.getByRole('button', { name: 'Hapus Atomic Habits' }));
    expect(mockOnDelete).toHaveBeenCalledTimes(1);
    expect(mockOnDelete).toHaveBeenCalledWith('2');
  });
});

