#!/usr/bin/env python3
"""
Simple FinTech Data Curator for demonstration purposes
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleFinTechCurator:
    """Simple financial data curator using yfinance"""
    
    def __init__(self):
        self.logger = logger
    
    def generate_dataset(self, symbol: str, days: int = 30):
        """Generate a simple financial dataset"""
        try:
            self.logger.info(f"Generating dataset for {symbol} for {days} days")
            
            # Get historical data using yfinance
            ticker = yf.Ticker(symbol)
            
            # Calculate start date
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days * 2)  # Get extra data for safety
            
            # Fetch historical data
            hist = ticker.history(start=start_date, end=end_date)
            
            if hist.empty:
                raise ValueError(f"No data found for symbol {symbol}")
            
            # Take only the last 'days' of data
            hist = hist.tail(days)
            
            # Prepare the data
            data = {
                "symbol": symbol,
                "generated_at": datetime.now().isoformat(),
                "days_requested": days,
                "days_returned": len(hist),
                "data": []
            }
            
            # Convert to list format
            for date, row in hist.iterrows():
                data_point = {
                    "date": date.strftime("%Y-%m-%d"),
                    "open": float(row['Open']),
                    "high": float(row['High']),
                    "low": float(row['Low']),
                    "close": float(row['Close']),
                    "volume": int(row['Volume']),
                    "adj_close": float(row['Adj Close'])
                }
                data["data"].append(data_point)
            
            # Add summary statistics
            data["summary"] = {
                "total_volume": int(hist['Volume'].sum()),
                "avg_volume": int(hist['Volume'].mean()),
                "price_range": {
                    "min": float(hist['Low'].min()),
                    "max": float(hist['High'].max()),
                    "current": float(hist['Close'].iloc[-1])
                },
                "volatility": float(hist['Close'].std())
            }
            
            self.logger.info(f"Successfully generated {len(hist)} data points for {symbol}")
            return data
            
        except Exception as e:
            self.logger.error(f"Error generating dataset: {str(e)}")
            # Return a mock dataset for demonstration
            return self._generate_mock_dataset(symbol, days)
    
    def _generate_mock_dataset(self, symbol: str, days: int):
        """Generate a mock dataset for demonstration when real data fails"""
        self.logger.info(f"Generating mock dataset for {symbol}")
        
        # Create mock data
        base_price = 150.0 + (hash(symbol) % 100)  # Different base price per symbol
        data = {
            "symbol": symbol,
            "generated_at": datetime.now().isoformat(),
            "days_requested": days,
            "days_returned": days,
            "data": [],
            "note": "This is mock data for demonstration purposes"
        }
        
        current_price = base_price
        for i in range(days):
            # Generate realistic price movement
            change = np.random.normal(0, 2)  # Random walk with volatility
            current_price += change
            
            # Ensure positive prices
            if current_price <= 0:
                current_price = base_price
            
            # Generate OHLC data
            open_price = current_price
            high_price = current_price + abs(np.random.normal(0, 1))
            low_price = current_price - abs(np.random.normal(0, 1))
            close_price = current_price + np.random.normal(0, 0.5)
            volume = int(np.random.normal(1000000, 200000))
            
            data_point = {
                "date": (datetime.now() - timedelta(days=days-i-1)).strftime("%Y-%m-%d"),
                "open": round(open_price, 2),
                "high": round(high_price, 2),
                "low": round(low_price, 2),
                "close": round(close_price, 2),
                "volume": max(volume, 100000),  # Ensure positive volume
                "adj_close": round(close_price, 2)
            }
            data["data"].append(data_point)
        
        # Add summary statistics
        prices = [d["close"] for d in data["data"]]
        volumes = [d["volume"] for d in data["data"]]
        
        data["summary"] = {
            "total_volume": sum(volumes),
            "avg_volume": int(np.mean(volumes)),
            "price_range": {
                "min": min(prices),
                "max": max(prices),
                "current": prices[-1]
            },
            "volatility": round(np.std(prices), 2)
        }
        
        return data

# Export the class
FinTechDataCurator = SimpleFinTechCurator
