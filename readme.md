# AI-Powered Text Summarizer

A Python-based Generative AI application that converts long text into concise, structured, and easy-to-read summaries using the Google Gemini API.

The application allows users to choose between multiple summarization formats and uses prompt engineering to generate summaries according to the selected preference.

## Features

* Summarizes long text using Generative AI
* Supports multi-paragraph text input
* Provides three summarization modes:

  * Short Summary
  * Detailed Summary
  * Bullet Point Summary
* Uses prompt engineering for structured output
* Integrates Google Gemini API with Python
* Includes input validation
* Includes API exception handling
* Securely manages the API key using environment variables

## Tech Stack

* Python
* Google Gemini API
* Generative AI
* Large Language Models (LLMs)
* Prompt Engineering
* python-dotenv

## Project Workflow

```text
User Input
    ↓
Select Summary Type
    ↓
Multi-Paragraph Text Input
    ↓
Input Validation
    ↓
Dynamic Prompt Creation
    ↓
Gemini API
    ↓
LLM Processing
    ↓
Generated Summary
    ↓
Display Result
```

## Project Structure

```text
AI-Text-Summarizer/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

Note: `.env` is excluded from GitHub using `.gitignore` because it contains the API key.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Text-Summarizer.git
```

### 2. Navigate to the Project

```bash
cd AI-Text-Summarizer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Gemini API Configuration

Create a `.env` file in the project directory.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Do not upload your `.env` file or API key to GitHub.

## Run the Application

Run:

```bash
python app.py
```

The application will display:

```text
AI-POWERED TEXT SUMMARIZER

Choose Summary Type:

1. Short Summary
2. Detailed Summary
3. Bullet Point Summary
```

Select the required summary type and paste your text.

For multi-line input, type:

```text
END
```

on a new line when you have finished entering the text.

The application will send the text and generated prompt to the Gemini API and display the resulting summary.

## Summarization Modes

### Short Summary

Generates a concise summary containing the most important information in approximately 4–5 sentences.

### Detailed Summary

Creates a more comprehensive structured summary while removing unnecessary repetition.

### Bullet Point Summary

Extracts the key information and presents it as concise bullet points for easier reading.

## How It Works

The user first selects the desired summary format and provides the text to summarize.

The Python application validates the input and dynamically constructs a prompt based on the selected summarization mode.

The prompt and user-provided content are sent to the Gemini model through the Gemini API.

The Large Language Model processes the content and generates the requested summary.

The Python application then extracts the generated text from the API response and displays it to the user.

## Error Handling

The application handles common problems such as:

* Missing Gemini API key
* Empty user input
* Invalid summary selection
* Gemini API request failures

This prevents the program from terminating unexpectedly and provides appropriate error messages to the user.

## Security

API credentials are stored in a local `.env` file rather than being hardcoded inside the Python source code.

The following files and directories are excluded through `.gitignore`:

```text
.env
.venv/
__pycache__/
*.pyc
```

This helps prevent sensitive credentials and unnecessary local files from being committed to the repository.

## Future Improvements

Possible improvements include:

* Web-based user interface
* PDF and text-file upload support
* Summary download functionality
* Custom summary length
* Multiple language support
* DOCX document summarization
* Summary history
* Improved handling of very large documents

## Learning Outcomes

This project provided practical experience with:

* Python programming
* Gemini API integration
* Generative AI applications
* Large Language Model interaction
* Prompt engineering
* Environment variables
* Exception handling
* Multi-line text processing
* Git and GitHub project management

## Author

Aradhana

Computer Science Engineering Undergraduate

Interested in Python, Generative AI, LLMs, and Agentic AI.
