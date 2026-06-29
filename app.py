from flask import Flask, render_template, jsonify, request
import pandas as pd
import pickle
from datetime import datetime, timedelta
import json

app = Flask(__name__)

# Load your model and data (replace with your actual files)
model = pickle.load(open('model.pkl', 'rb'))
data = pd.read_csv('supplychain_dataset_hourly1_noisy11.csv')

# Mock prediction function - replace with your actual model prediction
def predict_demand(input_data, days=30):
    """
    This is a placeholder function. Replace with your actual model prediction code.
    Returns a DataFrame with dates and predicted demand.
    """
    # Generate future dates
    last_date = pd.to_datetime(input_data['date'].max())
    future_dates = [last_date + timedelta(days=i) for i in range(1, days+1)]
    
    # Mock predictions - replace with actual model predictions
    predictions = [100 + i*2 + (i % 7)*5 for i in range(days)]
    
    return pd.DataFrame({
        'date': future_dates,
        'predicted_demand': predictions
    })

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_predictions', methods=['GET'])
def get_predictions():
    try:
        model = pickle.load(open('model.pkl', 'rb'))
        input_data = pd.read_csv('supplychain_dataset_hourly1_noisy11.csv')
        
        # For demonstration, using mock data
        input_data = pd.DataFrame({
            'date': pd.date_range(end=datetime.today(), periods=100),
            'demand': [50 + i + (i % 7)*10 for i in range(100)]
        })
        
        # Get predictions
        predictions = predict_demand(input_data)
        
        # Convert to HTML table
        predictions_html = predictions.to_html(classes='data-table', index=False)
        
        # Also prepare data for chart
        chart_data = {
            'dates': predictions['date'].dt.strftime('%Y-%m-%d').tolist(),
            'demand': predictions['predicted_demand'].tolist()
        }
        
        return jsonify({
            'success': True,
            'table_html': predictions_html,
            'chart_data': chart_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)