# AI Email Generator using LangChain

A simple AI-powered Email Generator built using **LangChain**, **Google Gemini API**, and **Streamlit**. The application uses **PromptTemplate** to generate professional emails based on the topic entered by the user.

## Features

* Generate professional emails from a given topic
* Uses LangChain PromptTemplate for dynamic prompt creation
* Powered by Google Gemini API
* Interactive Streamlit web interface
* Secure API key management using a `.env` file

## Tech Stack

* Python
* Streamlit
* LangChain
* Google Gemini API
* Python Dotenv

## Project Structure

```text
LangChain-Email-Generator/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/langchain-email-generator.git
```

Move to the project directory:

```bash
cd langchain-email-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GOOGLE_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

## How It Works

1. The user enters an email topic.
2. LangChain PromptTemplate creates a structured prompt.
3. Google Gemini generates a professional email.
4. The generated email is displayed in the Streamlit application.

## Learning Outcomes

Through this project, I learned:

* Using PromptTemplate in LangChain
* Creating reusable AI prompts
* Integrating Google Gemini with LangChain
* Building AI applications with Streamlit
* Managing API keys securely using environment variables

## Future Improvements

* Add email tone selection (Formal, Friendly, Professional)
* Generate email subject automatically
* Add email copy button
* Export email as PDF
* Add multiple email templates

## License

This project is created for learning and educational purposes.
