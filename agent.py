import json
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def load_data():
    with open("courses.json", "r") as f:
        courses = json.load(f)
    with open("student_profiles.json", "r") as f:
        profiles = json.load(f)
    return courses, profiles

def run_agent(profile, courses):
    system_prompt = f"""
    You are an AI Career & Learning Path Guidance Agent.
    Your task is to analyze a student's profile and recommend an ordered learning path from the provided course catalogue.

    RULES:
    1. Check prerequisites: Only recommend advanced courses if prerequisites are met or included earlier in the sequence.
    2. Respect known skills: Do not force students to repeat concepts they already know.
    3. Provide clear rationale: Explain WHY each course was chosen and how it connects to their goal.

    COURSE CATALOGUE:
    {json.dumps(courses, indent=2)}
    """

    user_input = f"""
    STUDENT PROFILE:
    - Name: {profile['name']}
    - Background: {profile['background']}
    - Known Skills: {profile['known_skills']}
    - Target Goal: {profile['target_goal']}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{system_prompt}\n\n{user_input}",
    )
    return response.text

if __name__ == "__main__":
    courses, profiles = load_data()
    print("=== Course Recommendation Agent Output ===\n")
    for profile in profiles:
        print(f"--- Processing Profile: {profile['name']} ---")
        output = run_agent(profile, courses)
        print(output)
        print("\n" + "="*40 + "\n")
