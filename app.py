from flask import Flask, render_template, jsonify
from datetime import datetime
import socket
import platform
import psutil
import time

app = Flask(__name__)
START_TIME = time.time()

DEVICES = [
    {"name": "Laptop", "ip": "127.0.0.1", "type": "Local System", "status": "Online"},
    {"name": "Router", "ip": "192.168.1.1", "type": "Network Device", "status": "Online"},
    {"name": "College Server", "ip": "192.168.1.10", "type": "Server", "status": "Online"},
    {"name": "Lab Printer", "ip": "192.168.1.25", "type": "Printer", "status": "Offline"},
]

def bytes_to_gb(value: int) -> float:
    return round(value / (1024 ** 3), 2)

def get_system_stats():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    net = psutil.net_io_counters()
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    return {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "processor": platform.processor() or "System Processor",
        "cpu_percent": psutil.cpu_percent(interval=0.2),
        "cpu_cores": psutil.cpu_count(logical=True),
        "ram_percent": memory.percent,
        "ram_total": bytes_to_gb(memory.total),
        "ram_used": bytes_to_gb(memory.used),
        "disk_percent": disk.percent,
        "disk_total": bytes_to_gb(disk.total),
        "disk_used": bytes_to_gb(disk.used),
        "network_sent": bytes_to_gb(net.bytes_sent),
        "network_recv": bytes_to_gb(net.bytes_recv),
        "packets_sent": net.packets_sent,
        "packets_recv": net.packets_recv,
        "boot_time": boot_time.strftime('%d %b %Y, %I:%M %p'),
        "app_uptime": int(time.time() - START_TIME),
        "checked_at": datetime.now().strftime('%I:%M:%S %p')
    }

@app.route('/')
def dashboard():
    stats = get_system_stats()
    online_devices = sum(1 for d in DEVICES if d['status'] == 'Online')
    offline_devices = len(DEVICES) - online_devices
    return render_template('dashboard.html', stats=stats, devices=DEVICES,
                           online_devices=online_devices, offline_devices=offline_devices)

@app.route('/api/stats')
def api_stats():
    return jsonify(get_system_stats())

@app.route('/api/devices')
def api_devices():
    return jsonify(DEVICES)

if __name__ == '__main__':
    app.run(debug=True)
