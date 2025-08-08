# PetYou AI Pet Social App
# Main application file

from flask import Flask, request, jsonify
from .ai_utils import generate_pet_profile_from_gemini

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to PetYou API!"

@app.route('/generate-profile', methods=['POST'])
def generate_profile():
    """
    API endpoint to generate a pet profile.
    Expects a JSON body with pet details like 'name', 'breed', 'age', 'personality'.
    """
    pet_info = request.get_json()

    # A single, robust check for valid input.
    if not pet_info or 'name' not in pet_info:
        return jsonify({"error": "Invalid input. A JSON body with a 'name' field is required."}), 400

    # Call the Gemini API to generate the profile
    try:
        profile_text = generate_pet_profile_from_gemini(pet_info)
        return jsonify({"profile": profile_text})
    except Exception as e:
        # Catch potential exceptions from the AI utility, e.g., API key not set
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
