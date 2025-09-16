from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Configure Flask for Replit environment - allow all hosts
app.config['SERVER_NAME'] = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/careers')
def careers():
    return render_template('careers.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        # Here you would typically process the contact form
        return jsonify({'status': 'success', 'message': 'Thank you for your message!'})
    return render_template('contact.html')

if __name__ == '__main__':
    # Configure for Replit environment
    port = int(os.environ.get('PORT', 5000))
    # Only enable debug mode in development
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug_mode)