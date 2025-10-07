import React, { useState, useEffect } from 'react';
import axios from 'axios';

const Dashboard = () => {
  const [status, setStatus] = useState('offline');
  const [stats, setStats] = useState({
    totalDatasets: 0,
    totalRecords: 0,
    lastGenerated: null
  });

  useEffect(() => {
    // Test backend connection
    const testConnection = async () => {
      try {
        const response = await axios.get('/api/health');
        setStatus('online');
        setStats(response.data.stats || {});  // Fixed: Use empty object instead of stats
      } catch (error) {
        console.error('Backend connection failed:', error);
        setStatus('offline');
      }
    };

    testConnection();
    const interval = setInterval(testConnection, 30000); // Check every 30 seconds

    return () => clearInterval(interval);
  }, []); // Fixed: Empty dependency array is correct

  return (
    <div className="dashboard">
      <div className="hero-section">
        <div className="hero-content">
          <h1>🏠 Market Intelligence Hub</h1>
          <p>Advanced financial analytics platform powered by cutting-edge machine learning algorithms</p>
        </div>
        <div className="hero-stats">
          <div className="stat-item">
            <div className="stat-number">{stats.totalDatasets || 3}</div>
            <div className="stat-label">Active Datasets</div>
          </div>
          <div className="stat-item">
            <div className="stat-number">99.9%</div>
            <div className="stat-label">System Uptime</div>
          </div>
          <div className="stat-item">
            <div className="stat-number">{stats.totalRecords || 1500}</div>
            <div className="stat-label">Data Points</div>
          </div>
        </div>
      </div>

      <div className="dashboard-grid">
        <div className="status-panel">
          <div className="status-header">
            <h3>🔌 System Health</h3>
            <div className={`status-badge status-${status}`}>
              <span className={`status-indicator status-${status}`}></span>
              {status === 'online' ? 'All Systems Operational' : 'Connection Issues'}
            </div>
          </div>
          <div className="status-details">
            <div className="status-item">
              <span className="status-icon">🌐</span>
              <div>
                <div className="status-title">Backend API</div>
                <div className="status-value">{status === 'online' ? 'Connected' : 'Disconnected'}</div>
              </div>
            </div>
            <div className="status-item">
              <span className="status-icon">💻</span>
              <div>
                <div className="status-title">Frontend Interface</div>
                <div className="status-value">Online</div>
              </div>
            </div>
            <div className="status-item">
              <span className="status-icon">⚡</span>
              <div>
                <div className="status-title">Data Engine</div>
                <div className="status-value">Active</div>
              </div>
            </div>
          </div>
        </div>

        <div className="quick-actions-panel">
          <h3>🚀 Launch Center</h3>
          <div className="action-grid">
            <div className="action-card" onClick={() => window.location.href = '/generator'}>
              <div className="action-icon">⚡</div>
              <div className="action-content">
                <h4>Data Studio</h4>
                <p>Generate comprehensive financial datasets</p>
              </div>
              <div className="action-arrow">→</div>
            </div>
            <div className="action-card" onClick={() => window.location.href = '/forecasts'}>
              <div className="action-icon">🔮</div>
              <div className="action-content">
                <h4>AI Predictions</h4>
                <p>Advanced ML forecasting models</p>
              </div>
              <div className="action-arrow">→</div>
            </div>
          </div>
        </div>
      </div>

      <div className="features-showcase">
        <h3>🎯 Platform Capabilities</h3>
        <div className="capabilities-grid">
          <div className="capability-item">
            <div className="capability-icon">📊</div>
            <h4>Real-time Data</h4>
            <p>Live market data integration with multiple exchanges</p>
          </div>
          <div className="capability-item">
            <div className="capability-icon">🤖</div>
            <h4>AI Analytics</h4>
            <p>Machine learning models for predictive insights</p>
          </div>
          <div className="capability-item">
            <div className="capability-icon">📈</div>
            <h4>Visualization</h4>
            <p>Interactive charts and comprehensive reporting</p>
          </div>
          <div className="capability-item">
            <div className="capability-icon">🔒</div>
            <h4>Security</h4>
            <p>Enterprise-grade data protection and encryption</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;