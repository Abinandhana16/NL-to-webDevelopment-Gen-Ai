# AI Website Generator using Generative AI

A complete full-stack application that generates responsive websites from natural language prompts using Google's Gemini AI.

## 🚀 Features
- **Natural Language to Website**: Enter any prompt and get a complete website.
- **Live Preview**: Instantly see the generated website in an iframe.
- **Code View**: Inspect the generated HTML and CSS code.
- **Download**: Save the generated website as a standalone `.html` file.
- **Dark/Light Mode**: Premium UI with glassmorphism design.
- **Responsive**: Works on all screen sizes.

## 🛠️ Tech Stack
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6)
- **Backend**: Python (Flask) with `requests` (Standard REST API approach)
- **AI**: Google Gemini API (`gemini-1.5-flash`) via direct HTTP calls

## 📋 Project Structure
```text
.
├── app.py                # Flask server & Gemini integration
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── templates/
│   └── index.html        # Main frontend structure
└── static/
    ├── css/
    │   └── style.css     # Premium styling & themes
    └── js/
        └── script.js      # Frontend logic & API calls
```

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher installed.
- A Google Gemini API Key. Get one at [Google AI Studio](https://aistudio.google.com/app/apikey).

### 2. Clone/Prepare the Project
Ensure all files are in the project folder.

### 3. Install Dependencies
Run the following command in your terminal/command prompt:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
1. Rename `.env.example` to `.env`.
2. Open `.env` and replace `your_api_key_here` with your actual Gemini API Key.
   ```text
   GEMINI_API_KEY=AIzaSy...
   ```

### 5. Run the Application
Start the Flask server:
```bash
python app.py
```

### 6. Access the App
Open your web browser and go to:
`http://127.0.0.1:5000`

## 💡 Prompt Examples
- "Create a minimalist portfolio for a graphic designer with a gallery section."
- "Build a modern landing page for a SaaS startup called 'CloudFlow'."
- "Design a cozy cafe website with a menu section and dark theme."

---
Built with ❤️ by AI Website Generator
