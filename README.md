# Social Media API

A REST API built with FastAPI and PostgreSQL featuring user authentication, post management, voting, and database migrations.

## Features
- User Registration & Login
- JWT Authentication
- OAuth2 Password Flow
- CRUD Operations for Posts
- Voting System
- PostgreSQL Database
- SQLAlchemy ORM
- Alembic Migrations

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- JWT

## Run Locally

pip install -r requirements.txt

alembic upgrade head

uvicorn app.main:app --reload
