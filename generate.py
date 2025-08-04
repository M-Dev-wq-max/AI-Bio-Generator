import os
from dotenv import load_dotenv
import google.generativeai as genai
from google.generativeai.types import GenerationConfig

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("models/gemini-1.5-flash")

def generate_professional_bio(domain, degree, experience, skills, hobbies="", keywords="", tone="Formal"):
    prompt = f"""
    You are a professional bio writer.

    Based on the following inputs, write a {tone.lower()} and grammatically correct professional bio for a freelancer or job seeker.
    Format it as a clean paragraph without lists.

    - Domain: {domain}
    - Degree: {degree}
    - Experience: {experience}
    - Skills: {skills}
    - Hobbies: {hobbies}
    - Keywords/Traits: {keywords}

    The tone should be {tone.lower()}, suitable for platforms like LinkedIn, Fiverr, or Upwork.
    """

    try:
        response = model.generate_content(prompt, generation_config=GenerationConfig(
            temperature=0.6,
            max_output_tokens=1024
        ))
        return response.text.strip()
    except Exception as e:
        return f"❌ Gemini API error: {e}"
