import PropTypes from 'prop-types';
import { NavLink } from 'react-router-dom';
import './Navbar.css';

/**
 * Navigasi utama aplikasi yang persisten di atas seluruh halaman.
 */
function Navbar({ brandName = 'PustakaKu', totalBooks = 0 }) {
  return (
    <header className="navbar">
      <div className="navbar-inner">
        <NavLink to="/" className="navbar-brand">
          <span className="navbar-logo" aria-hidden="true">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20" />
            </svg>
          </span>
          <span className="navbar-title-group">
            <span className="navbar-title">{brandName}</span>
            <span className="navbar-subtitle">Manajemen Buku Pribadi</span>
          </span>
        </NavLink>

        <nav className="navbar-links" aria-label="Navigasi utama">
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              `navbar-link${isActive ? ' navbar-link--active' : ''}`
            }
          >
            Koleksi Buku
          </NavLink>
          <NavLink
            to="/stats"
            className={({ isActive }) =>
              `navbar-link${isActive ? ' navbar-link--active' : ''}`
            }
          >
            Statistik
          </NavLink>
          <span className="navbar-count" title="Total buku tersimpan">
            {totalBooks} Buku
          </span>
        </nav>
      </div>
    </header>
  );
}

Navbar.propTypes = {
  brandName: PropTypes.string,
  totalBooks: PropTypes.number,
};

export default Navbar;

