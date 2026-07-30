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

You can use the included `.env.example` file as a reference.

## Running the Project

This project requires two terminals.

### Terminal 1 – Start the backend

```bash
cd backend
uvicorn app:app --reload
```

### Terminal 2 – Start the frontend server

```bash
cd frontend
python -m http.server 5500
```

Open your browser and navigate to:

```
http://localhost:5500
```

The application is now ready to use.

## Project Structure

```
hackathonreal1/
│
├── backend/
│   ├── app.py
│   ├── routes.py
│   ├── config.py
│   ├── gemma.py
│   ├── schemas.py
│   ├── requirements.txt
│   ├── .env.example
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── dashboard.js
│   ├── api.js
│   └── ...
│
├── .gitignore
└── README.md
```

## Environment Variables

Create a `.env` file inside the `backend` directory.

Example:

```env
GOOGLE_API_KEY=your_google_ai_api_key
```

The `.env` file is excluded from version control. Never commit your API key.

## Team

Built for the AI Security Hackathon.