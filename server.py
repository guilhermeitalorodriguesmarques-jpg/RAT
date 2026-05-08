from flask import Flask, request, jsonify
import os

app = Flask(__name__)
# Usamos una ruta relativa para que funcione en cualquier carpeta
LOG_FILE = 'logs.txt'

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        # Guardar en un archivo de texto en el directorio actual
        with open(LOG_FILE, 'a') as f:
            f.write(str(data) + '\n')
        
        return jsonify({"status": "success"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/dashboard', methods=['GET'])
def dashboard():
    try:
        if not os.path.exists(LOG_FILE):
            return "<body style='background:#121212;color:white;'><h1>No logs yet</h1></body>"
        
        with open(LOG_FILE, 'r') as f:
            logs = f.readlines()
        
        html = """
        <html>
        <head>
            <title>Dashboard Pro</title>
            <style>
                body { background-color: #121212; color: #ffffff; font-family: 'Courier New', monospace; padding: 20px; }
                table { width: 100%; border-collapse: collapse; margin-top: 20px; }
                th, td { border: 1px solid #444; padding: 12px; text-align: left; }
                th { background-color: #1f1f1f; color: #4caf50; }
                tr:nth-child(even) { background-color: #1a1a1a; }
                tr:hover { background-color: #252525; }
                .log-entry { color: #2196f3; }
            </style>
        </head>
        <body>
            <h1>Terminal Logs Dashboard</h1>
            <table>
                <tr><th>Raw Data / Output</th></tr>
        """
        for log in logs:
            html += f"<tr><td class='log-entry'>{log.strip()}</td></tr>"
        html += "</table></body></html>"
        return html
    except Exception as e:
        return f"<h1>Error: {e}</h1>"

if __name__ == '__main__':
    # CAMBIO DE PUERTO AL 18333
    app.run(host='0.0.0.0', port=18333, debug=False)