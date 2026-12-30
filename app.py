from flask import Flask, request, render_template, jsonify
from google import genai
import os

app = Flask(__name__)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_msg = request.form.get('question')
    try:
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=user_msg
        )
        return jsonify({'reply': response.text})
    except Exception as e:
        return jsonify({'reply': f'Error: {str(e)}'})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)