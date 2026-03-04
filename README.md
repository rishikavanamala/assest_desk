Digital Asset Management System (Hexathon 2024)

A Django-based backend system designed to efficiently manage and retrieve digital device assets.
Developed during Hexathon 2024, this project secured a Top 10 rank out of 300 participating teams.
🏆 Achievement

🥇 Ranked Top 10 out of 300 teams

Improved backend performance by optimizing database queries

Designed structured API workflows for efficient asset handling

📌 Project Overview

Managing digital assets manually can lead to inefficiencies, poor tracking, and slow retrieval times.

The Digital Asset Management System provides a scalable backend solution to:

Centralize asset records

Enable efficient searching and filtering

Optimize database queries

Improve API response times

Ensure structured backend workflows

This project focuses on backend architecture, database optimization, and REST API design.

✨ Key Features

✅ Add, update, and delete digital assets

✅ Retrieve assets by ID

✅ Search and filter assets efficiently

✅ Optimized database query handling

✅ RESTful API architecture

✅ PostgreSQL database integration

✅ Clean and scalable backend design

🛠 Tech Stack

Python

Django

Django REST Framework

PostgreSQL

🔄 Core Functionalities
1️⃣ Asset Management

Create new digital assets

Update asset details

Delete assets

Maintain structured asset records

2️⃣ Asset Retrieval

Fetch all assets

Retrieve asset by ID

Filter assets by category/type

Search assets using query parameters

3️⃣ Backend Optimization

Reduced unnecessary database queries

Improved response time

Structured API workflows

Enhanced performance for large datasets

git clone  https://github.com/rishikavanamala/assest_desk
python -m venv venv
Install Dependencies
pip install -r requirements.txt
Apply Migrations
python manage.py makemigrations
python manage.py migrate
Run Development Server
python manage.py runserver
Server will run at:
http://127.0.0.1:8000/