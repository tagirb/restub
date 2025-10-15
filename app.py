from flask import Flask
app = Flask(__name__)

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'DELETE'])
@app.route('/<path:path>', methods=['GET', 'POST', 'DELETE'])
def ok(path):
    return '', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
