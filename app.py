from flask import Flask, render_template

# Create a Flask application instance
app = Flask(__name__)

# Define a route for the root URL
@app.route('/')
def hello_world():
    return render_template('index.html')

# Optional: Allow running with python app.py as well
if __name__ == "__main__":
    # Debug mode enables auto-reload and detailed error pages
    app.run(debug=True)
