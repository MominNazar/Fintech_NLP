import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import DataGenerator from './components/DataGenerator';
import Forecasts from './components/Forecasts';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <nav className="navbar">
          <div className="nav-container">
            <div className="brand-section">
              <div className="logo">
                <span className="logo-icon">📈</span>
                <span className="brand-text">MarketData Pro</span>
              </div>
            </div>
            <ul className="nav-menu">
              <li><Link to="/" className="nav-item">
                <span className="nav-icon">🏠</span>
                <span>Overview</span>
              </Link></li>
              <li><Link to="/generator" className="nav-item">
                <span className="nav-icon">⚡</span>
                <span>Data Studio</span>
              </Link></li>
              <li><Link to="/forecasts" className="nav-item">
                <span className="nav-icon">🔮</span>
                <span>Predictions</span>
              </Link></li>
            </ul>
          </div>
        </nav>

        <main className="main-content">
          <div className="content-wrapper">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/generator" element={<DataGenerator />} />
              <Route path="/forecasts" element={<Forecasts />} />
            </Routes>
          </div>
        </main>
      </div>
    </Router>
  );
}

export default App;
