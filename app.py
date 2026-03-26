import streamlit as st
from openai import OpenAI

# 🔑 OpenRouter / OpenAI setup
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)

st.title("TalentScout Hiring Assistant 🤖")

# Step tracking
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.data = {}

questions = [
    "👋 Welcome to TalentScout! What's your full name?",
    "📧 Please enter your email address:",
    "📱 Your phone number:",
    "💼 Years of experience:",
    "🎯 Desired position:",
    "📍 Current location:",
    "💻 Your tech stack (e.g., Python, React, SQL):"
]

# Function to generate technical questions
def generate_questions(tech_stack):
    prompt = f"""
    Generate 3-5 technical interview questions for each of these technologies:
    {tech_stack}
    Keep them beginner to intermediate level.
    """

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# Display previous messages
if "chat" not in st.session_state:
    st.session_state.chat = []

for msg in st.session_state.chat:
    st.write(msg)

# Input
user_input = st.chat_input("Type here...")

if user_input:
    st.session_state.chat.append(f"👤: {user_input}")

    # Flow control
    step = st.session_state.step

    if step < len(questions):
        st.session_state.data[step] = user_input
        st.session_state.step += 1

        if st.session_state.step < len(questions):
            bot_msg = questions[st.session_state.step]
        else:
            tech_stack = user_input
            bot_msg = "🤖 Generating technical questions for your tech stack...\n\n"
            bot_msg += generate_questions(tech_stack)

    else:
        bot_msg = "🙏 Thank you! Our team will contact you soon."

    st.session_state.chat.append(bot_msg)

# Show updated chat
for msg in st.session_state.chat:
    st.write(msg)