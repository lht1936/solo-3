import sqlite3
import os
from datetime import datetime

DB_PATH = 'monitor.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hostname TEXT NOT NULL,
            cpu_usage REAL NOT NULL,
            memory_usage REAL NOT NULL,
            timestamp DATETIME NOT NULL
        )
    ''')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_hostname ON metrics(hostname)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_timestamp ON metrics(timestamp)')
    conn.commit()
    conn.close()

def insert_metric(hostname, cpu_usage, memory_usage):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO metrics (hostname, cpu_usage, memory_usage, timestamp)
        VALUES (?, ?, ?, ?)
    ''', (hostname, cpu_usage, memory_usage, datetime.utcnow().isoformat() + 'Z'))
    conn.commit()
    conn.close()

def get_metrics(hostname, start_time=None, end_time=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = 'SELECT cpu_usage, memory_usage, timestamp FROM metrics WHERE hostname = ?'
    params = [hostname]
    
    if start_time:
        query += ' AND timestamp >= ?'
        params.append(start_time)
    if end_time:
        query += ' AND timestamp <= ?'
        params.append(end_time)
    
    query += ' ORDER BY timestamp ASC'
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    return [{'cpu_usage': row[0], 'memory_usage': row[1], 'timestamp': row[2]} for row in rows]

def get_hosts():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT hostname FROM metrics')
    rows = cursor.fetchall()
    conn.close()
    return [row[0] for row in rows]

def get_average_metrics(hostname, start_time=None, end_time=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = 'SELECT AVG(cpu_usage), AVG(memory_usage), COUNT(*) FROM metrics WHERE hostname = ?'
    params = [hostname]
    
    if start_time:
        query += ' AND timestamp >= ?'
        params.append(start_time)
    if end_time:
        query += ' AND timestamp <= ?'
        params.append(end_time)
    
    cursor.execute(query, params)
    row = cursor.fetchone()
    conn.close()
    
    return {
        'avg_cpu': round(row[0], 2) if row[0] else 0,
        'avg_memory': round(row[1], 2) if row[1] else 0,
        'count': row[2]
    }
