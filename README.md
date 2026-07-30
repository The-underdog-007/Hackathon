# Prism AI

Prism AI is an AI prompt security auditing platform built using Google's Gemma models.

It analyzes system prompts for security vulnerabilities, generates red-team attack prompts, recommends a more secure version of the prompt, and assigns an AI readiness score.

## Features

- AI prompt security analysis
- Prompt injection detection
- Hallucination and privacy risk detection
- Automatic secure prompt generation
- Red-team attack generation
- AI readiness scoring
- Modern web dashboard

## Tech Stack

### Frontend
- HTML
- Tailwind CSS
- JavaScript

### Backend
- FastAPI
- Google GenAI SDK
- Python

### Model
- Gemma 4 31B IT

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd hackathonreal1
```

Install the backend dependencies:

```bash
cd backend
pip install -r requirements.txt
cd ..
```

Create a `.env` file inside the `backend` folder:

```env
GOOGLE_API_KEY=your_google_ai_api_key
```

## Running the Project

Start the entire application with a single command:

```bash
python run.py
```

This will:
- Start the FastAPI backend.
- Open the frontend automatically in your default browser.

## Project Structure

```
hackathonreal1/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .env.example
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── dashboard.js
│   └── ...
│
├── run.py
└── README.md
```

## Environment Variables

Create a file named `.env` inside the `backend` directory.

Example:

```env
GOOGLE_API_KEY=your_google_ai_api_key
```

A `.env.example` file is included for reference.

## Team

Built for the AI Security Hackathon.