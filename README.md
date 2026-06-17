# Social Media API

A RESTful API built with FastAPI and PostgreSQL featuring authentication, authorization, post management, voting functionality, and database migrations.

## Features

* User Registration & Authentication
* JWT Token-Based Authentication
* OAuth2 Password Flow
* CRUD Operations for Posts
* Voting System (Like/Unlike Posts)
* PostgreSQL Database Integration
* SQLAlchemy ORM
* Alembic Database Migrations
* Pydantic Data Validation

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Pydantic
* JWT Authentication
* Python

## Installation

```bash
git clone <repository-url>
cd Social-Media-API

pip install -r requirements.txt
```

## Database Migration

```bash
alembic upgrade head
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

## API Endpoints

### Authentication

* Register User
* Login User

### Posts

* Create Post
* Get All Posts
* Get Single Post
* Update Post
* Delete Post

### Votes

* Vote on a Post
* Remove Vote


