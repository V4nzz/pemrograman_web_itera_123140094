import PropTypes from 'prop-types';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { BookProvider, useBooks } from './context/BookContext.jsx';
import Navbar from './components/Navbar/Navbar.jsx';
import Home from './pages/Home/Home.jsx';
import Stats from './pages/Stats/Stats.jsx';
import NotFound from './pages/NotFound/NotFound.jsx';
import './App.css';

/**
 * Layout inti aplikasi yang membaca state global dari BookContext
 * lalu merender Navbar persisten dan daftar rute halaman.
 */
export function AppLayout({ brandName = 'PustakaKu' }) {
  const { books } = useBooks();

  return (
    <div className="app-shell">
      <Navbar brandName={brandName} totalBooks={books.length} />
      <main className="app-main">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/stats" element={<Stats />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
    </div>
  );
}

AppLayout.propTypes = {
  brandName: PropTypes.string,
};

/**
 * Root component yang membungkus aplikasi dengan BookProvider dan BrowserRouter.
 */
function App({ brandName = 'PustakaKu' }) {
  return (
    <BookProvider>
      <BrowserRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <AppLayout brandName={brandName} />
      </BrowserRouter>
    </BookProvider>
  );
}

App.propTypes = {
  brandName: PropTypes.string,
};

export default App;

