import { render, screen, fireEvent } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, test, expect, beforeEach } from 'vitest';
import { BookProvider, STORAGE_KEY } from './context/BookContext.jsx';
import { AppLayout } from './App.jsx';

function renderApp(initialRoute = '/', initialBooks) {
  return render(
    <BookProvider initialBooks={initialBooks}>
      <MemoryRouter
        initialEntries={[initialRoute]}
        future={{ v7_startTransition: true, v7_relativeSplatPath: true }}
      >
        <AppLayout />
      </MemoryRouter>
    </BookProvider>
  );
}

describe('PustakaKu App Integration', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  test('menambah buku baru melalui form dan menyimpannya ke localStorage', () => {
    renderApp('/', []);

    fireEvent.change(screen.getByLabelText(/judul buku/i), {
      target: { value: 'Bumi Manusia' },
    });
    fireEvent.change(screen.getByLabelText(/nama penulis/i), {
      target: { value: 'Pramoedya Ananta Toer' },
    });
    fireEvent.change(screen.getByRole('combobox', { name: /status buku/i }), {
      target: { value: 'beli' },
    });

    fireEvent.click(screen.getByRole('button', { name: /tambah buku/i }));

    expect(screen.getByText('Bumi Manusia')).toBeInTheDocument();
    expect(screen.getByText('Oleh Pramoedya Ananta Toer')).toBeInTheDocument();

    const saved = JSON.parse(window.localStorage.getItem(STORAGE_KEY));
    expect(saved).toHaveLength(1);
    expect(saved[0]).toMatchObject({
      title: 'Bumi Manusia',
      author: 'Pramoedya Ananta Toer',
      status: 'beli',
    });
  });

  test('memfilter buku berdasarkan status dan mencari berdasarkan judul atau penulis', () => {
    renderApp('/');

    // Filter status "Sedang Dibaca"
    fireEvent.click(screen.getByRole('button', { name: 'Sedang Dibaca' }));
    expect(screen.getByText('Atomic Habits')).toBeInTheDocument();
    expect(screen.queryByText('Clean Code')).not.toBeInTheDocument();
    expect(screen.queryByText('The Pragmatic Programmer')).not.toBeInTheDocument();

    // Kembali ke semua lalu cari berdasarkan nama penulis
    fireEvent.click(screen.getByRole('button', { name: 'Semua' }));
    fireEvent.change(screen.getByPlaceholderText(/cari berdasarkan judul atau penulis/i), {
      target: { value: 'Robert' },
    });

    expect(screen.getByText('Clean Code')).toBeInTheDocument();
    expect(screen.queryByText('Atomic Habits')).not.toBeInTheDocument();
  });

  test('berpindah ke halaman Statistik dan menampilkan ringkasan dari useBookStats', () => {
    renderApp('/');

    fireEvent.click(screen.getByRole('link', { name: 'Statistik' }));

    expect(
      screen.getByRole('heading', { name: /statistik koleksi buku/i })
    ).toBeInTheDocument();
    expect(screen.getByTestId('stat-total')).toHaveTextContent('3');
    expect(screen.getByTestId('stat-owned')).toHaveTextContent('1');
    expect(screen.getByTestId('stat-reading')).toHaveTextContent('1');
    expect(screen.getByTestId('stat-wishlist')).toHaveTextContent('1');
    expect(screen.getByText('Atomic Habits')).toBeInTheDocument();
  });
});

