from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from datetime import datetime
import os
import sys
import io
import csv
import json
import pandas as pd
from dotenv import load_dotenv

# Import simple curator
from simple_curator import FinTechDataCurator

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize data curator
curator = FinTechDataCurator()

# Store generated datasets in memory (for demo purposes)
generated_datasets = []

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint to test backend connectivity"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "FinTech DataGen Backend",
        "version": "1.0.0"
    })

@app.route('/api/generate', methods=['POST'])
def generate_data():
    """Generate financial dataset"""
    try:
        data = request.get_json()
        symbol = data.get('symbol', 'AAPL')
        days = data.get('days', 30)
        
        print(f"Generating data for {symbol} for {days} days...")
        
        # Generate data using the curator
        result = curator.generate_dataset(symbol, days)
        
        # Store the dataset for later use
        dataset_info = {
            "id": f"dataset_{len(generated_datasets) + 1}",
            "symbol": symbol,
            "exchange": data.get('exchange', 'NASDAQ'),
            "records": len(result.get('data', [])),
            "created_at": datetime.now().isoformat(),
            "name": f"{symbol} Dataset"
        }
        generated_datasets.append(dataset_info)
        
        return jsonify({
            "status": "success",
            "message": f"Generated dataset for {symbol}",
            "data": result,
            "dataset_id": dataset_info["id"],
            "symbol": symbol,
            "exchange": dataset_info["exchange"],
            "records_count": dataset_info["records"],
            "days": days
        })
        
    except Exception as e:
        print(f"Error generating data: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/datasets', methods=['GET'])
def list_datasets():
    """List available datasets"""
    try:
        # Return both generated datasets and demo datasets
        all_datasets = generated_datasets.copy()
        
        # Add demo datasets if no user-generated datasets exist
        if not all_datasets:
            all_datasets = [
                {
                    "id": "demo_AAPL",
                    "symbol": "AAPL",
                    "name": "Apple Inc.",
                    "created_at": datetime.now().isoformat(),
                    "exchange": "NASDAQ",
                    "records": 100
                },
                {
                    "id": "demo_TSLA", 
                    "symbol": "TSLA",
                    "name": "Tesla Inc.",
                    "created_at": datetime.now().isoformat(),
                    "exchange": "NASDAQ",
                    "records": 100
                },
                {
                    "id": "demo_BTC_USD",
                    "symbol": "BTC-USD",
                    "name": "Bitcoin",
                    "created_at": datetime.now().isoformat(),
                    "exchange": "Crypto",
                    "records": 100
                }
            ]
        
        return jsonify({
            "status": "success",
            "datasets": all_datasets
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get analytics data"""
    try:
        analytics = {
            "total_datasets": 3,
            "total_predictions": 15,
            "models_available": ["Moving Average", "ARIMA"],
            "last_updated": datetime.now().isoformat()
        }
        
        return jsonify({
            "status": "success",
            "analytics": analytics
        })
        
    except Exception as e:
        return jsonify({
            "status": "error", 
            "message": str(e)
        }), 500

@app.route('/api/predictions_summary', methods=['GET'])
def get_predictions_summary():
    """Get predictions (simplified version)"""
    try:
        predictions = [
            {
                "id": "pred_1",
                "symbol": "AAPL",
                "model": "Moving Average",
                "prediction": 150.25,
                "confidence": 0.85,
                "created_at": datetime.now().isoformat()
            }
        ]
        
        return jsonify({
            "status": "success",
            "predictions": predictions
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/prices', methods=['GET'])
def get_prices():
    """Get price data for a symbol"""
    try:
        symbol = request.args.get('symbol', 'AAPL')
        limit = int(request.args.get('limit', 100))
        
        # Generate mock price data
        data = curator.generate_dataset(symbol, min(limit // 7, 30))  # Generate enough data
        
        # Format as expected by frontend
        rows = []
        for item in data['data']:
            rows.append({
                'date': item['date'],
                'open': item['open'],
                'high': item['high'],
                'low': item['low'],
                'close': item['close'],
                'volume': item['volume']
            })
        
        return jsonify({
            "status": "success",
            "rows": rows[:limit],
            "symbol": symbol,
            "count": len(rows[:limit])
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/forecast/run', methods=['POST'])
def run_forecast():
    """Run forecast with selected models"""
    try:
        data = request.get_json()
        symbol = data.get('symbol', 'AAPL')
        models = data.get('models', ['ma'])
        preview_horizon_hours = data.get('preview_horizon_hours', 24)
        ensemble = data.get('ensemble', False)
        
        print(f"Running forecast for {symbol} with models: {models}")
        
        # Generate mock forecast data
        forecast_data = {
            "symbol": symbol,
            "models": [],
            "horizon_hours": preview_horizon_hours,
            "ensemble": ensemble,
            "dates": []
        }
        
        # Generate dates for the forecast
        import datetime
        base_date = datetime.datetime.now()
        for i in range(min(preview_horizon_hours, 72)):  # Limit to 72 hours
            forecast_date = base_date + datetime.timedelta(hours=i)
            forecast_data["dates"].append(forecast_date.strftime("%Y-%m-%d %H:%M"))
        
        # Generate mock predictions for each model
        base_price = 150.0 + (hash(symbol) % 50)  # Different base price per symbol
        
        for model in models:
            predictions = []
            current_price = base_price
            
            for i in range(len(forecast_data["dates"])):
                # Generate realistic price movement
                change = (hash(f"{symbol}{model}{i}") % 10 - 5) * 0.5  # -2.5 to +2.5
                current_price += change
                predictions.append(round(current_price, 2))
            
            model_data = {
                "model": model.upper(),
                "predicted_values": predictions,
                "horizon_hours": preview_horizon_hours,
                "accuracy": round(0.75 + (hash(model) % 25) / 100, 2)  # Mock accuracy
            }
            forecast_data["models"].append(model_data)
        
        # Add ensemble prediction if requested
        if ensemble and len(forecast_data["models"]) > 1:
            ensemble_predictions = []
            for i in range(len(forecast_data["dates"])):
                # Average of all model predictions
                avg_prediction = sum(model["predicted_values"][i] for model in forecast_data["models"]) / len(forecast_data["models"])
                ensemble_predictions.append(round(avg_prediction, 2))
            
            ensemble_data = {
                "model": "ENSEMBLE",
                "predicted_values": ensemble_predictions,
                "horizon_hours": preview_horizon_hours,
                "accuracy": round(0.85 + (hash("ensemble") % 10) / 100, 2)
            }
            forecast_data["models"].append(ensemble_data)
        
        return jsonify({
            "status": "success",
            "preview": forecast_data
        })
        
    except Exception as e:
        print(f"Error running forecast: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/get_historical', methods=['GET'])
def get_historical_public():
    """Public endpoint for historical data"""
    try:
        symbol = request.args.get('symbol', 'AAPL')
        limit = int(request.args.get('limit', 100))
        
        # Generate historical data
        data = curator.generate_dataset(symbol, min(limit // 7, 30))
        
        # Format for public endpoint
        historical_data = {
            "symbol": symbol,
            "data": data['data'][:limit],
            "count": len(data['data'][:limit]),
            "generated_at": datetime.now().isoformat()
        }
        
        return jsonify(historical_data)
        
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route('/get_forecast', methods=['GET'])
def get_forecast_public():
    """Public endpoint for forecast data"""
    try:
        symbol = request.args.get('symbol', 'AAPL')
        models = request.args.get('models', 'ma,arima').split(',')
        limit = int(request.args.get('limit', 5))
        
        # Generate forecast data
        forecast_data = {
            "symbol": symbol,
            "models": models,
            "predictions": []
        }
        
        base_price = 150.0 + (hash(symbol) % 50)
        
        for model in models:
            predictions = []
            current_price = base_price
            
            for i in range(limit):
                change = (hash(f"{symbol}{model}{i}") % 10 - 5) * 0.5
                current_price += change
                predictions.append(round(current_price, 2))
            
            model_prediction = {
                "model": model.upper(),
                "predicted_values": predictions,
                "forecast_horizon": 24,
                "accuracy": round(0.75 + (hash(model) % 25) / 100, 2),
                "timestamp": datetime.now().isoformat()
            }
            forecast_data["predictions"].append(model_prediction)
        
        return jsonify(forecast_data)
        
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route('/api/predictions', methods=['GET'])
def get_predictions_alt():
    """Get predictions for public endpoints (array format)"""
    try:
        symbol = request.args.get('symbol', 'AAPL')
        models = request.args.get('models', 'ma,arima').split(',')
        limit = int(request.args.get('limit', 5))
        
        # Generate predictions data that matches frontend expectations
        predictions_data = []
        base_price = 150.0 + (hash(symbol) % 50)
        
        for model in models:
            predicted_values = []
            current_price = base_price
            
            for i in range(limit):
                change = (hash(f"{symbol}{model}{i}") % 10 - 5) * 0.5
                current_price += change
                predicted_values.append(round(current_price, 2))
            
            prediction = {
                "model": model.upper(),
                "predicted_values": predicted_values,
                "forecast_horizon": 24,
                "accuracy": round(0.75 + (hash(model) % 25) / 100, 2),
                "timestamp": datetime.now().isoformat()
            }
            predictions_data.append(prediction)
        
        # Return in the format expected by frontend (with .data property)
        return jsonify(predictions_data)
        
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route('/api/predictions', methods=['POST'])
def create_prediction():
    """Create prediction (simplified version)"""
    try:
        data = request.get_json()
        symbol = data.get('symbol', 'AAPL')
        model = data.get('model', 'Moving Average')
        
        # Simple mock prediction
        prediction = {
            "id": f"pred_{datetime.now().timestamp()}",
            "symbol": symbol,
            "model": model,
            "prediction": 150.25 + (hash(symbol) % 10),
            "confidence": 0.85,
            "created_at": datetime.now().isoformat()
        }
        
        return jsonify({
            "status": "success",
            "prediction": prediction
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/datasets/<dataset_id>/csv', methods=['GET'])
def download_csv(dataset_id):
    """Download dataset as CSV"""
    try:
        # Generate mock data for download
        symbol = dataset_id if dataset_id != 'undefined' else 'AAPL'
        data = curator.generate_dataset(symbol, 7)
        
        # Create CSV content
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close'])
        
        # Write data rows
        for row in data['data']:
            writer.writerow([
                row['date'],
                row['open'],
                row['high'],
                row['low'],
                row['close'],
                row['volume'],
                row['adj_close']
            ])
        
        # Create response
        output.seek(0)
        response = app.response_class(
            output.getvalue(),
            mimetype='text/csv',
            headers={'Content-Disposition': f'attachment; filename={symbol}_data.csv'}
        )
        
        return response
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Error generating CSV: {str(e)}"
        }), 500

@app.route('/api/datasets/<dataset_id>/json', methods=['GET'])
def download_json(dataset_id):
    """Download dataset as JSON"""
    try:
        # Generate mock data for download
        symbol = dataset_id if dataset_id != 'undefined' else 'AAPL'
        data = curator.generate_dataset(symbol, 7)
        
        # Create response
        response = app.response_class(
            json.dumps(data, indent=2),
            mimetype='application/json',
            headers={'Content-Disposition': f'attachment; filename={symbol}_data.json'}
        )
        
        return response
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Error generating JSON: {str(e)}"
        }), 500

if __name__ == '__main__':
    print("🚀 Starting FinTech DataGen Backend (Simplified Version)")
    print("📊 Available endpoints:")
    print("   GET  /api/health - Health check")
    print("   POST /api/generate - Generate financial data")
    print("   GET  /api/datasets - List datasets")
    print("   GET  /api/analytics - Get analytics")
    print("   GET  /api/predictions - Get predictions")
    print("   POST /api/predictions - Create prediction")
    print("\n🌐 Server will be available at: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
