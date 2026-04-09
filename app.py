from flask import Flask, render_template_string, request

app = Flask(__name__)

# This is the HTML template stored as a string
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Multiplication Table</title>
    <style>
        body { font-family: sans-serif; margin: 40px; }
        .result { margin-top: 20px; padding: 10px; border-left: 5px solid #2196F3; background: #f9f9f9; }
    </style>
</head>
<body>
    <h2>Multiplication Table Generator</h2>
    <form method="POST">
        <input type="number" name="number" placeholder="Enter a number" required>
        <button type="submit">Generate Table</button>
    </form>

    {% if number %}
        <div class="result">
            <h3>Table for {{ number }}:</h3>
            {% for i in range(1, 11) %}
                <p>{{ number }} x {{ i }} = {{ number * i }}</p>
            {% endfor %}
        </div>
    {% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    number = None
    if request.method == 'POST':
        # Get input from the form
        try:
            number = int(request.form.get('number'))
        except (ValueError, TypeError):
            number = None
            
    return render_template_string(HTML_TEMPLATE, number=number)

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
