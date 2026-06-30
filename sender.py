from flask import Flask, request, jsonify, send_file
from datetime import datetime
import socket
import requests
import io

app = Flask(__name__)
messages = []

RECEIVER_IP = "192.168.130.110"

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return '127.0.0.1'

def test_connection():
    try:
        requests.get(f"http://{RECEIVER_IP}:5001/", timeout=2)
        print(f"[+] Receiver reachable at {RECEIVER_IP}:5001")
        return True
    except Exception as e:
        print(f"[-] Cannot reach receiver: {e}")
        return False

print("\n[*] Testing connection to receiver...")
test_connection()

@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SENDER</title>
        <link href="https://fonts.googleapis.com/css2?family=Audiowide&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Audiowide', cursive;
                background: #012630;
                padding: 20px;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }

            .container {
                max-width: 900px;
                width: 90%;
                margin: 0 auto;
                background: #023b45;
                border-radius: 28px;
                padding: 12px;
                box-shadow: 0 20px 35px rgba(0, 0, 0, 0.5), 0 0 30px rgba(5, 242, 219, 0.25);
                border: 1px solid rgba(5, 242, 219, 0.3);
            }

            h2 {
                color: #05F2DB;
                font-family: 'Audiowide', cursive;
                font-size: 24px;
                letter-spacing: 1px;
                margin-bottom: 6px;
                text-shadow: 0 0 10px rgba(5, 242, 219, 0.5);
                border-left: 0px solid #D9048E;
                padding-left: 16px;
            }

            .info {
                background: rgba(1, 35, 38, 0.7);
                backdrop-filter: blur(4px);
                padding: 8px;
                margin-bottom: 15px;
                text-align: center;
                border-radius: 60px;
                font-size: 12px;
                color: #05F2DB;
                font-family: 'Audiowide', cursive;
                border: 1px solid rgba(5, 242, 219, 0.3);
                box-shadow: 0 0 5px rgba(5, 242, 219, 0.2);
            }

            .info strong {
                color: #F205CB;
                text-shadow: 0 0 5px rgba(242, 5, 203, 0.3);
            }

            #msgs {
                height: 350px;
                overflow-y: auto;
                background: #011217;
                padding: 10px;
                border-radius: 20px;
                margin-bottom: 15px;
                border: 1px solid rgba(5, 242, 219, 0.2);
                box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.3), 0 0 10px rgba(5, 242, 219, 0.1);
            }

            #msgs::-webkit-scrollbar {
                width: 6px;
            }
            #msgs::-webkit-scrollbar-track {
                background: #012326;
                border-radius: 8px;
            }
            #msgs::-webkit-scrollbar-thumb {
                background: #05F2DB;
                border-radius: 8px;
                box-shadow: 0 0 5px rgba(5, 242, 219, 0.5);
            }

            .msg {
                background: rgba(2, 83, 115, 0.5);
                padding: 8px 12px;
                margin: 8px 0;
                border-radius: 16px;
                border-left: 4px solid rgba(0, 200, 255, 0.9);
                transition: all 0.2s ease;
                color: #00d4ff;
                backdrop-filter: blur(2px);
                font-weight: 500;
                text-shadow: 0 0 5px rgba(0, 200, 255, 0.5);
                box-shadow: 0 0 5px rgba(0, 200, 255, 0.1);
            }

            .msg:hover {
                transform: translateX(3px);
                border-left-color: rgba(0, 200, 255, 1);
                background: rgba(2, 83, 115, 0.7);
                box-shadow: 0 0 10px rgba(0, 200, 255, 0.2);
            }

            .name {
                font-weight: bold;
                color: #00e5ff;
                font-family: 'Audiowide', cursive;
                font-size: 0.85rem;
                letter-spacing: 0.5px;
                text-shadow: 0 0 8px rgba(0, 229, 255, 0.6);
            }

            .time {
                font-size: 9px;
                color: #D9048E;
                float: right;
                font-family: monospace;
                background: rgba(1, 35, 38, 0.6);
                padding: 2px 6px;
                border-radius: 30px;
                text-shadow: 0 0 3px rgba(217, 4, 142, 0.3);
            }

            .msg div {
                color: #00d4ff;
                margin-top: 4px;
                font-size: 13px;
                text-shadow: 0 0 4px rgba(0, 200, 255, 0.4);
            }

            input {
                width: calc(100% - 24px);
                padding: 10px 16px;
                margin: 6px 0;
                border: 1px solid rgba(5, 242, 219, 0.3);
                border-radius: 60px;
                font-size: 13px;
                font-family: 'Audiowide', cursive;
                background: #011217;
                color: #00e5ff;
                transition: all 0.2s;
                outline: none;
            }

            input:focus {
                border-color: rgba(0, 200, 255, 0.8);
                box-shadow: 0 0 0 3px rgba(0, 200, 255, 0.2), 0 0 10px rgba(0, 200, 255, 0.3);
                background: #021a1f;
            }

            input::placeholder {
                color: rgba(0, 200, 255, 0.3);
                font-family: 'Audiowide', cursive;
                font-size: 11px;
            }

            button {
                width: 100%;
                padding: 10px;
                background: rgba(217, 4, 142, 0.8);
                color: white;
                border: none;
                border-radius: 60px;
                cursor: pointer;
                font-size: 14px;
                font-family: 'Audiowide', cursive;
                letter-spacing: 1px;
                margin-top: 8px;
                transition: all 0.25s ease;
                box-shadow: 0 3px 0 #4a012f, 0 0 10px rgba(217, 4, 142, 0.3);
                text-transform: uppercase;
                backdrop-filter: blur(4px);
            }

            button:hover {
                background: rgba(242, 5, 203, 0.9);
                transform: translateY(-2px);
                box-shadow: 0 5px 0 #4a012f, 0 0 15px rgba(242, 5, 203, 0.5);
            }

            button:active {
                transform: translateY(2px);
                box-shadow: 0 2px 0 #4a012f, 0 0 10px rgba(242, 5, 203, 0.3);
            }

            .success {
                background: rgba(5, 242, 219, 0.25);
                color: #05F2DB;
                padding: 8px;
                border-radius: 60px;
                text-align: center;
                margin-top: 12px;
                font-family: 'Audiowide', cursive;
                font-weight: bold;
                border-left: 4px solid #05F2DB;
                animation: fadeSlide 0.3s ease;
                backdrop-filter: blur(4px);
                font-size: 11px;
                text-shadow: 0 0 5px rgba(5, 242, 219, 0.5);
                box-shadow: 0 0 10px rgba(5, 242, 219, 0.2);
            }

            .error {
                background: rgba(217, 4, 142, 0.25);
                color: #D9048E;
                padding: 8px;
                border-radius: 60px;
                text-align: center;
                margin-top: 12px;
                font-family: 'Audiowide', cursive;
                border-left: 4px solid #D9048E;
                animation: fadeSlide 0.3s ease;
                backdrop-filter: blur(4px);
                font-size: 11px;
                text-shadow: 0 0 5px rgba(217, 4, 142, 0.3);
                box-shadow: 0 0 10px rgba(217, 4, 142, 0.2);
            }

            @keyframes fadeSlide {
                from {
                    opacity: 0;
                    transform: translateY(-6px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            #status {
                font-family: 'Audiowide', cursive;
                font-size: 11px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>SENDER</h2>
            <div class="info">
                Sending to: <strong>""" + RECEIVER_IP + """:5001</strong>
            </div>
            <div id="msgs"></div>
            <input type="text" id="name" placeholder="Your name" autocomplete="off" />
            <input type="text" id="msg" placeholder="Type your message..."
                onkeypress="if(event.key==='Enter') send()" autocomplete="off" />
            <button onclick="send()">SEND MESSAGE</button>
            <div id="status"></div>
        </div>

        <script>
            let userName = '';

            async function send() {
                if (!userName) {
                    userName = document.getElementById('name').value.trim();
                    if (!userName) {
                        alert('Enter your name first');
                        return;
                    }
                }
                let msg = document.getElementById('msg').value.trim();
                if (!msg) {
                    alert('Please type a message');
                    return;
                }

                let statusDiv = document.getElementById('status');
                statusDiv.innerHTML = 'Sending...';
                statusDiv.className = '';

                try {
                    let response = await fetch('/proxy_send', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ name: userName, msg: msg })
                    });

                    let result = await response.json();

                    if (result.status === 'blocked') {
                        statusDiv.innerHTML = 'Message sent!';
                        statusDiv.className = 'success';
                    } else if (result.status === 'ok' || result.status === 'forwarded') {
                        statusDiv.innerHTML = 'Message sent successfully!';
                        statusDiv.className = 'success';
                    } else {
                        throw new Error(result.status);
                    }

                } catch (err) {
                    statusDiv.innerHTML = 'Failed: ' + err.message;
                    statusDiv.className = 'error';
                }

                setTimeout(() => {
                    statusDiv.innerHTML = '';
                    statusDiv.className = '';
                }, 3000);

                document.getElementById('msg').value = '';
            }

            setInterval(() => {
                fetch('/get_local')
                    .then(r => r.json())
                    .then(data => {
                        let div = document.getElementById('msgs');
                        div.innerHTML = '';
                        data.slice().reverse().forEach(m => {
                            div.innerHTML += '<div class=\"msg\">' +
                                '<span class=\"name\">' + escapeHtml(m.name) + '</span>' +
                                '<span class=\"time\">' + escapeHtml(m.time) + '</span>' +
                                '<div>' + escapeHtml(m.msg) + '</div>' +
                                '</div>';
                        });
                    })
                    .catch(e => console.warn("Poll error:", e));
            }, 1000);

            function escapeHtml(str) {
                if (!str) return '';
                return str.replace(/[&<>]/g, function(m) {
                    if (m === '&') return '&amp;';
                    if (m === '<') return '&lt;';
                    if (m === '>') return '&gt;';
                    return m;
                });
            }
        </script>
    </body>
    </html>
    """

@app.route('/proxy_send', methods=['POST'])
def proxy_send():
    data = request.json

    messages.append({
        'name': data.get('name'),
        'msg': data.get('msg'),
        'time': datetime.now().strftime('%H:%M:%S')
    })

    try:
        resp = requests.post(
            f"http://{RECEIVER_IP}:5001/send",
            json=data,
            timeout=5
        )
        return jsonify({'status': 'ok'})
    except requests.exceptions.ConnectionError:
        return jsonify({'status': 'blocked'})
    except Exception as e:
        print(f"[!] proxy_send error: {e}")
        return jsonify({'status': 'error', 'detail': str(e)})

@app.route('/get_local')
def get_local():
    return jsonify(messages[-50:])

if __name__ == '__main__':
    ip = get_local_ip()
    print("\n" + "="*55)
    print("  SENDER - RUNNING")
    print("="*55)
    print(f"  URL:      http://{ip}:5005")
    print(f"  Sending to receiver: {RECEIVER_IP}:5001")
    print("\n  Open browser to the URL above")
    print("="*55 + "\n")

    app.run(host='0.0.0.0', port=5005, debug=False, threaded=True)