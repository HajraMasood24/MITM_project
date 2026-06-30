from flask import Flask, request, jsonify
from datetime import datetime
import socket

app = Flask(__name__)
messages = []

def get_local_ip():
    """Get the actual LAN IP address"""
    try:
        # Connect to external server to get real IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return '127.0.0.1'

# Enable CORS for browser requests
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
    return response

@app.route('/')
def index():
    local_ip = get_local_ip()
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>RECEIVER</title>
        <style>
            body {{ font-family: Arial; background: #f093fb; padding: 20px; }}
            .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 20px; padding: 20px; }}
            h2 {{ color: #f5576c; }}
            #msgs {{ height: 400px; overflow-y: auto; background: #f7f9fc; padding: 10px; border-radius: 10px; }}
            .msg {{ background: white; padding: 10px; margin: 5px 0; border-left: 4px solid #f5576c; }}
            .name {{ font-weight: bold; color: #f5576c; }}
            .time {{ font-size: 11px; color: gray; float: right; }}
            .info {{ background: #d4edda; padding: 10px; margin-bottom: 15px; text-align: center; border-radius: 8px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>📥 RECEIVER</h2>
            <div class="info">
                ✅ My IP: <strong>{local_ip}</strong><br>
                📡 Listening on port 5001<br>
                🔗 Give this IP to Sender: <strong style="font-size: 18px;">{local_ip}</strong>
            </div>
            <div id="msgs"></div>
        </div>
        <script>
            setInterval(() => {{
                fetch('/get_msgs').then(r=>r.json()).then(data => {{
                    let div = document.getElementById('msgs');
                    div.innerHTML = '';
                    data.forEach(m => {{
                        div.innerHTML += `<div class="msg">
                            <span class="name">${{m.name}}</span>
                            <span class="time">${{m.time}}</span>
                            <div>${{m.msg}}</div>
                        </div>`;
                    }});
                }});
            }}, 1000);
        </script>
    </body>
    </html>
    """

@app.route('/get_msgs')
def get_msgs():
    return jsonify(messages[-100:])

@app.route('/send', methods=['POST', 'OPTIONS'])
def send():
    if request.method == 'OPTIONS':
        return '', 200
    
    data = request.json
    msg_data = {
        'name': data.get('name', 'Unknown'),
        'msg': data.get('msg', ''),
        'time': datetime.now().strftime('%H:%M:%S')
    }
    messages.append(msg_data)
    print(f"\n[✓ RECEIVED] {msg_data['name']}: {msg_data['msg']}")
    return 'OK', 200

if __name__ == '__main__':
    ip = get_local_ip()
    print("\n" + "="*60)
    print("📥 RECEIVER - RUNNING")
    print("="*60)
    print(f"✅ Receiver IP: {ip}")
    print(f"✅ Port: 5001")
    print(f"✅ Status: LISTENING on all interfaces")
    print(f"\n📌 GIVE THIS IP TO SENDER: {ip}")
    print("="*60 + "\n")
    
    # CRITICAL: Bind to 0.0.0.0 to accept connections from other devices
    app.run(host='0.0.0.0', port=5001, debug=False, threaded=True)