# 🤖 TalentScout Hiring Assistant Chatbot

## 📌 Project Overview

The TalentScout Hiring Assistant is an AI-powered chatbot designed to streamline the initial screening process of candidates. It collects essential candidate details and generates technical interview questions based on the candidate's declared tech stack.

## 🚀 Features

* 👋 Interactive chatbot interface using Streamlit
* 📋 Step-by-step candidate information collection
* 💻 Tech stack-based dynamic question generation
* 🧠 Context-aware conversation flow
* ✅ Professional conversation ending
* ⚡ Fast and lightweight application

## 🛠️ Tech Stack

* Python
* Streamlit
* OpenRouter API (LLM - GPT model)

## 📂 Project Structure

TalentScout-Chatbot/
│
├── app.py
├── requirements.txt
└── README.md

## ⚙️ Installation & Setup

### 1. Clone the repository

git clone https://github.com/your-username/TalentScout-Chatbot.git
cd TalentScout-Chatbot

### 2. Install dependencies

pip install -r requirements.txt

### 3. Add API Key

Replace your API key in app.py:
api_key="YOUR_OPENROUTER_API_KEY"

### 4. Run the application

streamlit run app.py

## 🧠 How It Works

1. The chatbot greets the user
2. Collects candidate details step-by-step:

   * Name
   * Email
   * Phone
   * Experience
   * Role
   * Location
   * Tech Stack
3. Generates 3–5 technical questions per technology
4. Maintains a structured conversation flow
5. Ends the conversation professionally

## 🧪 Example Interaction

User: Hi
Bot: What's your name?
User: Prateek
Bot: Please enter your email...
User: Python, Django
Bot: Generates technical questions

## ⚠️ Challenges Faced

* Managing conversation flow step-by-step
* Generating relevant technical questions dynamically
* Handling API errors and model issues

## 💡 Future Improvements

* Store candidate data in a database
* Add authentication system
* Deploy on cloud (Streamlit Cloud / AWS)
* Add multilingual support
* Improve UI/UX


## 🔗 GitHub Repository

https://github.com/Prateekbaliyan/talentscout_chatbot
## 🙌 Acknowledgements

* Streamlit Documentation
* OpenRouter API
* Prompt Engineering techniques

## 📌 Author

Prateek Baliyan
