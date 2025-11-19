import streamlit as st
from google import genai
from google.genai import types

# --------------------------------------------
# 🔑 Your Gemini API Key (IMPORTANT)
# --------------------------------------------
GEMINI_API_KEY = "AIzaSyA7H43UT8c8yU7pt3Sz40BzL4HIT8Xksno"   # <-- Put your Gemini API key here

# Initialize the Gemini AI client
client = genai.Client(api_key=GEMINI_API_KEY)


# ----------------------------------------------------
# Function to generate AI response from Gemini API
# ----------------------------------------------------
def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API."""
    try:
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)]
            )
        ]

        config_params = types.GenerateContentConfig(temperature=temperature)

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=config_params
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


# ----------------------------------------------------
# Streamlit UI Setup
# ----------------------------------------------------
def main():
    st.title("AI Teaching Assistant")
    st.write("Welcome! You can ask me anything about your subjects and I will help you 😊")

    # User Input
    user_input = st.text_input("Enter your question:")

    if user_input:
        st.write(f"*Your question:* {user_input}")

        # AI Response
        response = generate_response(user_input)
        st.write(f"*AI's answer:* {response}")
    else:
        st.write("Please enter a question to ask.")


# ----------------------------------------------------
# Run App
# ----------------------------------------------------
if __name__ == "__main__":
    # your code here
    main()
#how to run and install the required package
#pip install streamlit google-genai
#streamlit run app.py 