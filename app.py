from flask import Flask, render_template, jsonify, request
from database import init_db, get_metrics, get_hosts, get_average_metrics
from collector import start_collector
import os

app = Flask(__name__)

init_db()
start_collector(interval=60)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/hosts')
def hosts():
    return jsonify(get_hosts())

@app.route('/api/metrics')
def metrics():
    hostname = request.args.get('hostname')
    start_time = request.args.get('start_time')
    end_time = request.args.get('end_time')
    
    if not hostname:
        return jsonify({'error': 'hostname is required'}), 400
    
    data = get_metrics(hostname, start_time, end_time)
    return jsonify(data)

@app.route('/api/average')
def average():
    hostname = request.args.get('hostname')
    start_time = request.args.get('start_time')
    end_time = request.args.get('end_time')
    
    if not hostname:
        return jsonify({'error': 'hostname is required'}), 400
    
    data = get_average_metrics(hostname, start_time, end_time)
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5001)
