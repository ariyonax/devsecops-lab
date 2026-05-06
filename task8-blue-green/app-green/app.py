from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <body style='font-family:Arial; text-align:center; margin-top:100px; background-color:#e8f8e8;'>
        <h1 style='color:green;'>🟢 GREEN Version - v2.0</h1>
        <p>This is the NEW version being deployed</p>
        <p>Deployed via Blue-Green Strategy</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
