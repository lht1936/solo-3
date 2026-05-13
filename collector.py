import psutil
import socket
import time
import threading
from database import init_db, insert_metric

def get_hostname():
    return socket.gethostname()

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

def get_memory_usage():
    memory = psutil.virtual_memory()
    return memory.percent

def collect_once():
    hostname = get_hostname()
    cpu = get_cpu_usage()
    memory = get_memory_usage()
    insert_metric(hostname, cpu, memory)
    print(f'[{time.strftime("%Y-%m-%d %H:%M:%S")}] {hostname} - CPU: {cpu}%, Memory: {memory}%')

def start_collector(interval=60):
    init_db()
    print(f'Starting collector with {interval}s interval...')
    print(f'Hostname: {get_hostname()}')
    
    def collector_loop():
        while True:
            try:
                collect_once()
            except Exception as e:
                print(f'Error collecting metrics: {e}')
            time.sleep(interval)
    
    thread = threading.Thread(target=collector_loop, daemon=True)
    thread.start()
    return thread

if __name__ == '__main__':
    init_db()
    collect_once()
