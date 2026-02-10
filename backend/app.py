import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from services.job_fetcher import JobFetcher
from services.ai_service import AIService

# Load environment variables (GROQ_API_KEY, etc.)
load_dotenv()

app = Flask(__name__)
# Interview Tip: CORS allows your React app (on port 5173) to talk to Flask (on port 5000)
CORS(app)

# Initialize our services
fetcher = JobFetcher()
ai = AIService()

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    job_url = data.get('url')
    
    # In a production app, this would come from your Vector DB (Pinecone)
    # For now, we use a placeholder of your best skills
    user_experience = "Expertise in Python, Flask, React, and LangChain with 2 years of project experience."

    if not job_url:
        return jsonify({"error": "URL is required"}), 400

    try:
        # 1. Scrape the job
        job_data = fetcher.fetch(job_url)
        if "error" in job_data:
            return jsonify({"error": job_data["error"]}), 500

        # 2. Generate the email
        email = ai.generate_email(job_data, user_experience)

        return jsonify({
            "success": True,
            "job_title": job_data['title'],
            "email": email
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    # Use environment PORT for production (Render/Railway)
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)