from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
import base64

app = Flask(__name__)

# Load data
df = pd.read_csv('patient_data.csv')

app.route('/')
def index():
    return render_template('index.html')

app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    df = pd.read_csv(file)
    return redirect(url_for('dashbord'))

app.route('/dashbord')
def dashboard():
    # Create charts
    disease_count = df.groupby('Disease').size().reset_index(name='Count')
    plt.figure(figsize=(10, 6))
    plt.bar(disease_count['Disease'], disease_count['Count'])
    plt.title('Disease-wise Patient Count')
    img = BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()

    return render_template('dashbord.html', plot_url=plot_url)

if __name__ == '__main__':
    app.run(debug=True)

# This code creates a simple Flask app that allows users to upload a CSV file and displays a dashboard with charts.

# You'll also need to create templates for the index and dashboard pages. Here's an example index.html:

