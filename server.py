from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        # Guardar en un archivo de texto
        with open('/home/user/logs.txt', 'a') as f:
            f.write(str(data) + '\n')
        
        return jsonify({"status": "success"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/dashboard', methods=['GET'])
def dashboard():
    try:
        if not os.path.exists('/home/user/logs.txt'):
            return "<h1>No logs yet</h1>"
        
        with open('/home/user/logs.txt', 'r') as f:
            logs = f.readlines()
        
        html = """
        <html>
        <head>
            <title>Dashboard</title>
            <style>
                body { background-color: #121212; color: #ffffff; font-family: Arial, sans-serif; }
                table { width: 100%; border-collapse: collapse; }
                th, td { border: 1px solid #333; padding: 8px; text-align: left; }
                th { background-color: #333; }
                .date { color: #ffeb3b; }
                .command { color: #4caf50; }
                .response { color: #2196f3; }
            </style>
        </head>
        <body>
            <h1>Logs Dashboard</h1>
            <table>
                <tr><th>Log</th></tr>
        """
        for log in logs:
            html += f"<tr><td>{log.strip()}</td></tr>"
        html += "</table></body></html>"
        return html
    except Exception as e:
        return f"<h1>Error: {e}</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)