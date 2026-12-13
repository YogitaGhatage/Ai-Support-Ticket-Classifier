# AI Support Ticket Classifier

A Django web app and REST API that uses AI to categorize support tickets
and rate their urgency, with a live stats dashboard.

## Features
- AI classification (category, urgency, one-line summary) using Google Gemini
- Background processing: tickets save instantly and are classified asynchronously
- User signup/login, with tickets private to each user
- Stats dashboard with charts (Chart.js)
- REST API built with Django REST Framework
- Automated tests

## Tech stack
Python, Django, Django REST Framework, SQLite, Google Gemini API, Chart.js

## Run locally
1. git clone <your repo url>
2. python -m venv venv, then activate it
3. pip install -r requirements.txt
4. Copy .env.example to .env and add your free Gemini API key
5. python manage.py migrate
6. python manage.py runserver

## API
- GET/POST /api/tickets/
- GET /api/tickets/<id>/
- GET /api/stats/

## Design notes
- AI code is isolated in classifier.py, so the model provider can be swapped easily.
- AI output is validated before saving, and failures are handled gracefully.
