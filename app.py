import sys
from flask import Flask, request, jsonify
app = Flask(__name__)

def log(msg):
    print(msg, file=sys.stderr, flush=True)

@app.before_request
def log_request():
    log(f">>> {request.method} {request.path}")
    log(f"Headers: {dict(request.headers)}")
    if request.data:
        log(f"Body: {request.data.decode('utf-8', errors='ignore')}")
    else:
        log("Body: <empty>")

@app.after_request
def log_response(response):
    log(f"<<< Response {response.status_code}")
    log(f"Headers: {dict(response.headers)}")
    try:
        body_preview = response.get_data(as_text=True)[:500]
        log(f"Body: {body_preview if body_preview else '<empty>'}")
    except Exception as e:
        log(f"Could not read response body: {e}")
    log("-----")
    return response

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'DELETE'])
@app.route('/<path:path>', methods=['GET', 'POST', 'DELETE'])
def default(path):
    return '', 200

@app.route('/sso', methods=['POST'])
def sso():
    return jsonify({
        'access_token': 1234,
        'expires_in': 3600,
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
