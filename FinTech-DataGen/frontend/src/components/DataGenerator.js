import React, { useState } from 'react';
import axios from 'axios';

const DataGenerator = () => {
  const [formData, setFormData] = useState({
    symbol: 'AAPL',
    exchange: 'NASDAQ',
    days: '7'
  });
  const [isGenerating, setIsGenerating] = useState(false);
  const [result, setResult] = useState(null);
  const [generatedData, setGeneratedData] = useState(null);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsGenerating(true);
    setResult(null);
    setGeneratedData(null);

    try {
      // Convert days to integer
      const daysInt = parseInt(formData.days);
      if (isNaN(daysInt) || daysInt < 1) {
        throw new Error('Days must be a positive number');
      }

      const response = await axios.post('/api/generate', {
        symbol: formData.symbol,
        exchange: formData.exchange,
        days: daysInt,
        dataType: 'financial'
      });
      
      setResult({
        success: true,
        data: response.data
      });
      
      // Store the generated data for download
      setGeneratedData(response.data);
      
    } catch (error) {
      setResult({
        success: false,
        error: error.response?.data?.error || error.message || 'Failed to generate data'
      });
    } finally {
      setIsGenerating(false);
    }
  };

  const downloadCSV = async () => {
    if (!generatedData) return;
    
    try {
      const response = await axios.get(`/api/datasets/${generatedData.dataset_id}/csv`, {
        responseType: 'blob'
      });
      const blob = new Blob([response.data], { type: 'text/csv' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${formData.symbol}_${formData.exchange}_data.csv`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error('Error downloading CSV:', error);
      alert('Error downloading CSV file');
    }
  };

  const downloadJSON = async () => {
    if (!generatedData) return;
    
    try {
      const response = await axios.get(`/api/datasets/${generatedData.dataset_id}/json`);
      const blob = new Blob([JSON.stringify(response.data, null, 2)], { type: 'application/json' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${formData.symbol}_${formData.exchange}_data.json`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error('Error downloading JSON:', error);
      alert('Error downloading JSON file');
    }
  };

  return (
    <div className="data-generator">
      <div className="generator-header">
        <div className="header-content">
          <h1>⚡ Financial Data Studio</h1>
          <p>Advanced market data generation with intelligent analysis</p>
        </div>
        <div className="header-visual">
          <div className="floating-icons">
            <span className="icon-1">📊</span>
            <span className="icon-2">📈</span>
            <span className="icon-3">💰</span>
            <span className="icon-4">🎯</span>
          </div>
        </div>
      </div>

      <div className="generator-layout">
        <div className="input-section">
          <div className="form-container">
            <div className="form-header">
              <h3>🔧 Configuration Panel</h3>
              <p>Configure your dataset parameters</p>
            </div>
            
            <form onSubmit={handleSubmit} className="generator-form">
              <div className="input-row">
                <div className="input-group">
                  <label htmlFor="symbol">Trading Symbol</label>
                  <input
                    type="text"
                    id="symbol"
                    name="symbol"
                    value={formData.symbol}
                    onChange={handleInputChange}
                    placeholder="e.g., AAPL, TSLA, GOOGL..."
                    required
                  />
                </div>
                <div className="input-group">
                  <label htmlFor="exchange">Exchange</label>
                  <input
                    type="text"
                    id="exchange"
                    name="exchange"
                    value={formData.exchange}
                    onChange={handleInputChange}
                    placeholder="e.g., NASDAQ, NYSE..."
                    required
                  />
                </div>
              </div>

              <div className="input-row">
                <div className="input-group full-width">
                  <label htmlFor="days">Historical Period (Days)</label>
                  <input
                    type="number"
                    id="days"
                    name="days"
                    value={formData.days}
                    onChange={handleInputChange}
                    placeholder="Enter number of days..."
                    min="1"
                    required
                  />
                </div>
              </div>

              <div className="submit-section">
                <button 
                  type="submit" 
                  className="generate-btn"
                  disabled={isGenerating}
                >
                  <span className="btn-icon">{isGenerating ? '⚡' : '🚀'}</span>
                  <span className="btn-text">
                    {isGenerating ? 'Processing Data...' : 'Generate Dataset'}
                  </span>
                </button>
              </div>
            </form>
          </div>
        </div>

        <div className="result-section">
          {result && (
            <div className="result-container">
              <div className="result-header">
                <h3>📊 Generation Results</h3>
                <div className={`result-status ${result.success ? 'success' : 'error'}`}>
                  {result.success ? '✅ Success' : '❌ Error'}
                </div>
              </div>
              
              {result.success ? (
                <div className="result-content">
                  <div className="result-summary">
                    <div className="summary-item">
                      <div className="summary-icon">📈</div>
                      <div className="summary-info">
                        <div className="summary-label">Symbol</div>
                        <div className="summary-value">{result.data.symbol}</div>
                      </div>
                    </div>
                    <div className="summary-item">
                      <div className="summary-icon">🏢</div>
                      <div className="summary-info">
                        <div className="summary-label">Exchange</div>
                        <div className="summary-value">{result.data.exchange}</div>
                      </div>
                    </div>
                    <div className="summary-item">
                      <div className="summary-icon">📊</div>
                      <div className="summary-info">
                        <div className="summary-label">Records</div>
                        <div className="summary-value">{result.data.records_count}</div>
                      </div>
                    </div>
                    <div className="summary-item">
                      <div className="summary-icon">📅</div>
                      <div className="summary-info">
                        <div className="summary-label">Period</div>
                        <div className="summary-value">{result.data.days} days</div>
                      </div>
                    </div>
                  </div>
                  
                  <div className="export-section">
                    <h4>💾 Download Options</h4>
                    <div className="export-buttons">
                      <button 
                        className="export-btn csv-btn" 
                        onClick={downloadCSV}
                      >
                        <span className="export-icon">📊</span>
                        <span className="export-text">CSV Format</span>
                      </button>
                      <button 
                        className="export-btn json-btn" 
                        onClick={downloadJSON}
                      >
                        <span className="export-icon">📄</span>
                        <span className="export-text">JSON Format</span>
                      </button>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="error-content">
                  <p className="error-message">⚠️ {result.error}</p>
                </div>
              )}
            </div>
          )}
          
          {!result && (
            <div className="placeholder-result">
              <div className="placeholder-icon">📊</div>
              <h4>Ready to Generate</h4>
              <p>Configure your parameters and click generate to create your dataset</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default DataGenerator;