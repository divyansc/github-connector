# GitHub Connector API

## 📌 Overview

This project is a simple backend application built using FastAPI that integrates with GitHub's REST API.

It allows users to:

* Fetch repositories of a user
* List issues of a repository
* Create issues
* Fetch commits from a repository

---

## ⚙️ Setup Instructions

1. Clone the repository:

```
git clone <your-repo-link>
cd github-connector
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Create a `.env` file and add your GitHub token:

```
GITHUB_TOKEN=your_token_here
```

---

## ▶️ How to Run

Run the server using:

```
uvicorn main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 🔗 API Endpoints

### 1. Get Repositories

```
GET /repos?username=...
```

### 2. Get Issues

```
GET /issues?owner=...&repo=...
```

### 3. Create Issue

```
POST /create-issue
```

### 4. Get Commits

```
GET /commits?owner=...&repo=...
```

---

## 🔐 Authentication

Uses GitHub Personal Access Token stored securely in `.env` file.

---

## 🚀 Tech Stack

* Python
* FastAPI
* Requests

---

## 📌 Notes

* `.env` file is ignored using `.gitignore`
* Swagger UI is available at `/docs` for testing APIs

---

## 📹 Project Demo Video
https://drive.google.com/file/d/1ZbkxLRgVTfG7N53-1vFbDi54rnorbwko/view?usp=sharing
