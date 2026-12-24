# 🤖 My First LLM Application

A beginner-friendly Python application that connects to a Large Language Model (LLM) using the **Groq API**. This project demonstrates how to send user prompts to an AI model and receive AI-generated responses directly in the terminal.

## 🎯 Project Objective

The objective of this project is to understand the fundamentals of LLM application development, including Python environment setup, API integration, environment variable management, and Git version control.

## 🛠️ Tech Stack

- **Python 3.13** – Programming language
- **Groq API** – LLM inference
- **GPT-OSS 20B** – AI model
- **python-dotenv** – Environment variable management
- **Git & GitHub** – Version control and repository hosting
- **Visual Studio Code** – Development environment

## ✨ Features

- Connects a Python application to an LLM.
- Accepts custom prompts from users.
- Generates AI-powered responses.
- Securely loads API keys through environment variables.
- Keeps sensitive credentials out of the GitHub repository.
- Includes basic API error handling.

## 📁 Project Structure

```text
internship-enquiry-assistant-agent/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .env          # Local only – not uploaded
└── venv/         # Local virtual environment
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/MeetDave-25/internship-enquiry-assistant-agent.git
```

```bash
cd internship-enquiry-assistant-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from the [Groq Developer Console](https://console.groq.com/keys).

### 6. Run the application

```bash
python main.py
```

Enter your prompt when requested and receive an AI-generated response in your terminal.

## 🔐 Security

- API credentials are stored in a local `.env` file.
- The `.env` file is excluded using `.gitignore`.
- Virtual environment files are not committed to GitHub.
- API keys are never hardcoded into the application.

**Never publish your API key or commit your `.env` file.**

## 📚 Learning Outcomes

Through this project, I learned:

1. Setting up a Python development environment.
2. Creating and managing virtual environments.
3. Installing Python packages using pip.
4. Understanding API keys and authentication.
5. Connecting Python applications to LLM APIs.
6. Managing environment variables securely.
7. Using Git and GitHub for project version control.

## 👨‍💻 Author

**Meet Dave**

GitHub: [@MeetDave-25](https://github.com/MeetDave-25)

Portfolio: [meetdave.tech](https://www.meetdave.tech/)

---

*Developed as part of an AI/LLM Engineering Internship practical assignment.*
