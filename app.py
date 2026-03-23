import os
import requests
import json
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
# Enable CORS for all routes
CORS(app)

# Configuration
# OPTION 1: Add your API Key here directly (Easiest)
API_KEY = "".strip() 

# OPTION 2: Use .env file (Advanced)
if API_KEY == "PASTE_YOUR_API_KEY_HERE":
    API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-flash-lite-latest"  # Switching to Lite model for higher free-tier quota
# We will construct API_URL inside the function

@app.route('/')
def home():
    """Serve the main frontend page."""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_website():
    """
    Endpoint to generate website code based on user prompt.
    Uses direct REST API call for compatibility.
    """
    if not API_KEY or API_KEY in ["your_api_key_here", "PASTE_YOUR_API_KEY_HERE"]:
        return jsonify({"error": "Gemini API Key is still a placeholder. Please paste your actual key in line 17 of app.py or in the .env file."}), 400

    # Construct the API URL dynamically
    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"

    data = request.json
    user_prompt = data.get('prompt')

    if not user_prompt:
        return jsonify({"error": "Prompt cannot be empty."}), 400

    try:
        # Extreme Prompt Engineering to Stop Mirroring
        system_instruction = (
            "You are a world-class Web Designer. Your task is to generate a SINGLE-PAGE website for a specific business or purpose. \n\n"
            "STRICT PROHIBITIONS:\n"
            "1. DO NOT generate an 'AI Website Generator' or any code tool.\n"
            "2. DO NOT include any sidebars with input boxes or textareas.\n"
            "3. DO NOT include 'Live Preview' or 'Source Code' tabs.\n"
            "4. DO NOT mirror the interface the user is currently using.\n\n"
            "REQUIREMENTS:\n"
            "1. Create a REAL website (e.g., Luxury Watch Shop, Modern Dental Clinic, Photography Portfolio).\n"
            "2. Use Semantic HTML5: <nav>, <header>, <main>, <section>, <footer>.\n"
            "3. Visuals: Use high-end CSS (Glassmorphism, Gradients) but applied to the BUSINESS theme.\n"
            "4. Content: Use realistic text and placeholders. Total code must be under 800 lines.\n"
            "5. Output ONLY the code starting with <!DOCTYPE html>."
        )
        
        full_text_prompt = f"{system_instruction}\n\nUser Request: {user_prompt}"
        
        # Prepare the payload for Gemini REST API
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": full_text_prompt}
                    ]
                }
            ]
        }
        
        # Make the request to Google API
        headers = {'Content-Type': 'application/json'}
        response = requests.post(api_url, headers=headers, data=json.dumps(payload))
        
        if response.status_code != 200:
            error_data = response.text
            print(f"Gemini API Error (Status {response.status_code}): {error_data}")
            return jsonify({"error": f"API Error {response.status_code}: {error_data}"}), 500

        # Parse response
        result = response.json()
        try:
            generated_code = result['candidates'][0]['content']['parts'][0]['text']
            
            # Clean up potential markdown backticks
            if "```html" in generated_code:
                generated_code = generated_code.split("```html")[1].split("```")[0].strip()
            elif "```" in generated_code:
                generated_code = generated_code.split("```")[1].split("```")[0].strip()
                
            return jsonify({"code": generated_code})
        except (KeyError, IndexError) as e:
            print(f"Parsing Error: {str(e)}")
            return jsonify({"error": "Failed to parse API response. Please try a different prompt."}), 500

    except Exception as e:
        print(f"Server Error: {str(e)}")
        return jsonify({"error": "An unexpected error occurred on the server."}), 500

if __name__ == '__main__':
    # Ensure templates and static directories exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    app.run(debug=True, port=5000)
