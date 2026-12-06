import { useState, useEffect } from 'react';

/**
 * Custom hook untuk menyinkronkan state React dengan window.localStorage.
 * @param {string} key - Kunci penyimpanan di localStorage.
 * @param {*} initialValue - Nilai bawaan jika key belum ada atau gagal dibaca.
 * @returns {[*, Function]} Pasangan nilai state dan fungsi setter-nya.
 */
export function useLocalStorage(key, initialValue) {
  // Lazy initializer: baca localStorage hanya saat komponen pertama kali mount
  const [storedValue, setStoredValue] = useState(() => {
    if (typeof window === 'undefined') {
      return initialValue;
    }

    try {
      const item = window.localStorage.getItem(key);
      return item !== null ? JSON.parse(item) : initialValue;
    } catch (error) {
      console.error(`Gagal membaca localStorage untuk key "${key}":`, error);
      return initialValue;
    }
  });

  // Sinkronkan setiap perubahan storedValue kembali ke localStorage
  useEffect(() => {
    if (typeof window === 'undefined') {
      return;
    }

    try {
      window.localStorage.setItem(key, JSON.stringify(storedValue));
    } catch (error) {
      console.error(`Gagal menyimpan localStorage untuk key "${key}":`, error);
    }
  }, [key, storedValue]);

  return [storedValue, setStoredValue];
}

