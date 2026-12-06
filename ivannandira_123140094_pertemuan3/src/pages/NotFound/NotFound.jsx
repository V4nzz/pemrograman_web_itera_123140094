import PropTypes from 'prop-types';
import { Link } from 'react-router-dom';
import './NotFound.css';

/**
 * Fallback page untuk rute URL yang tidak terdaftar pada React Router.
 */
function NotFound({ message = 'Halaman yang kamu cari tidak ditemukan.' }) {
  return (
    <section className="not-found-card" aria-labelledby="not-found-title">
      <span className="not-found-code">404</span>
      <h1 id="not-found-title" className="not-found-heading">
        Halaman Tidak Ditemukan
      </h1>
      <p className="not-found-text">{message}</p>
      <Link to="/" className="not-found-link">
        Kembali ke Koleksi
      </Link>
    </section>
  );
}

NotFound.propTypes = {
  message: PropTypes.string,
};

export default NotFound;

