from flask import Flask, send_from_directory, render_template_string
import os

app = Flask(__name__)

# This is our main page
@app.route('/')
def index():
    # We serve the index.html from the root directory
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    # AI Studio requires the app to run on port 3000
    app.run(host='0.0.0.0', port=3000)
