# This is your first Python web app!
# Flask is a "framework" - it helps you build websites easily

from flask import Flask

# Create your app
app = Flask(__name__)

# This is a "route" - it tells your app what to show when someone visits
@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My First App</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    text-align: center;
                }
                .container {
                    padding: 40px;
                    background: rgba(255,255,255,0.1);
                    border-radius: 20px;
                }
                h1 { font-size: 3em; margin-bottom: 10px; }
                p { font-size: 1.3em; opacity: 0.9; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🚀 Hello World!</h1>
                <p>My first app is live on Railway!</p>
                <p>I built this myself.</p>
            </div>
        </body>
    </html>
    """

# This starts your app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
