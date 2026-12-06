import { useMemo } from 'react';

/**
 * Custom hook untuk menghitung statistik koleksi buku berdasarkan statusnya.
 * Menggunakan useMemo agar perhitungan ulang hanya terjadi saat daftar buku berubah.
 * @param {Array<Object>} books - Daftar buku dari state global.
 * @returns {Object} Ringkasan jumlah, persentase per status, dan daftar buku yang sedang dibaca.
 */
export function useBookStats(books = []) {
  return useMemo(() => {
    const safeBooks = Array.isArray(books) ? books : [];
    const total = safeBooks.length;

    const owned = safeBooks.filter((book) => book.status === 'milik').length;
    const reading = safeBooks.filter((book) => book.status === 'baca').length;
    const wishlist = safeBooks.filter((book) => book.status === 'beli').length;

    const calcPercent = (count) => (total > 0 ? Math.round((count / total) * 100) : 0);

    const currentlyReading = safeBooks.filter((book) => book.status === 'baca');

    return {
      total,
      owned,
      reading,
      wishlist,
      ownedPercent: calcPercent(owned),
      readingPercent: calcPercent(reading),
      wishlistPercent: calcPercent(wishlist),
      currentlyReading,
    };
  }, [books]);
}

