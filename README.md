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

Dashboard - (<img width="1917" height="1027" alt="Dashboard png" src="https://github.com/user-attachments/assets/12880e3e-011d-4a5c-bc4e-8f55548a0cc8" />)
SignIn - (<img width="1917" height="1031" alt="SignIn" src="https://github.com/user-attachments/assets/0c8f189e-2bb1-4274-86c6-85b660e3023a" />)
Login - (<img width="1917" height="1030" alt="LogIn" src="https://github.com/user-attachments/assets/9fc66990-4da0-4548-85fa-7332f85a5114" />)
TicketList - (<img width="1917" height="1030" alt="TicketList" src="https://github.com/user-attachments/assets/8f0fe6b1-7405-4ee8-8927-e273c04e4a77" />)
UserAccount - (<img width="1912" height="1031" alt="UserAccount" src="https://github.com/user-attachments/assets/004e87b3-f3bc-4c47-ad7d-5a32c8112f03" />)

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
