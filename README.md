
# My First LLM Application

## Overview
This project demonstrates how to connect a Python application
to a Large Language Model (LLM) using the Groq API.

## Technologies Used
- Python
- Groq API
- python-dotenv
- Git and GitHub
- VS Code

## Features
- Secure API key management using environment variables.
- Sends user prompts to an AI model.
- Displays AI-generated responses in the terminal.
- Basic error handling.

## Project Structure

Internship-Agent/
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md

## Installation

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate it on Windows:

   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file and add:

   GROQ_API_KEY=your_api_key_here

6. Run the application:

   python main.py

## Security
API keys are stored in `.env`.
The `.env` file is excluded from Git using `.gitignore`.

## Author
Meet Dave
