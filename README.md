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

Frontend
- HTML
- Tailwind CSS
- JavaScript

Backend
- FastAPI
- Google GenAI SDK
- Python

Model
- Gemma 4 31B IT

## Installation

Clone the repository

```bash
git clone <repository-url>
cd Hackathon
```

Install backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` folder.

Example:

```env
GOOGLE_API_KEY=your_google_ai_api_key
```

Start the backend

```bash
uvicorn app:app --reload
```

Open `frontend/index.html` in your browser.

## Project Structure

```
backend/
frontend/
README.md
```

## Team

Built for the AI Security Hackathon.