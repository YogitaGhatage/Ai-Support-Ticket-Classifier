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

## Screenshots

Ticket - <img width="1916" height="1027" alt="image" src="https://github.com/user-attachments/assets/f597eb42-f49e-407a-9917-941dc8ce7417" />

Dashboard - <img width="1861" height="1030" alt="image" src="https://github.com/user-attachments/assets/c1bab2ea-82f3-4bd4-b2c0-0d95ed50c293" />

Add New Ticket - <img width="1917" height="1031" alt="image" src="https://github.com/user-attachments/assets/7e68f944-2bdc-403b-a3b0-99e1ba978524" />

API - <img width="1917" height="1031" alt="image" src="https://github.com/user-attachments/assets/0b8f8477-50b7-4dcd-81cf-58eb148ab52b" />

SignUp - <img width="1917" height="1027" alt="image" src="https://github.com/user-attachments/assets/5fe7aa68-15d5-4759-8d46-eadbf460e24a" />

Login - <img width="1917" height="1030" alt="image" src="https://github.com/user-attachments/assets/fc382614-033f-4fbf-af5c-7deb338cc021" />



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
