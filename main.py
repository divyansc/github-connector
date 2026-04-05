from fastapi import FastAPI, HTTPException
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#Create FastAPI app
app = FastAPI()

#Get GitHub token
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

#Headers for authentication
headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}"
}

# -------------------------------------------
# 1. Get repositories of a user
@app.get("/repos")
def get_repos(username: str):
    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url,headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=400,detail="Error fetching repositories")
    
    return response.json()

# -------------------------------------------
# 2. Get issues of a repository
@app.get("/issues")
def get_issues(owner: str, repo: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"

    response = requests.get(url,headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Error fetching issues")
    
    return response.json()

# -------------------------------------------
# 3. Create an issue in a repository
@app.post("/create-issue")
def create_issue(owner:str, repo:str, title:str):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    data = {
        "title": title
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code != 201:
        raise HTTPException(status_code=400, detail="Error creating issue")

    return response.json()

# -------------------------------------------
# 4. Get pull requests of a repository
@app.get("/commits")
def get_commits(owner:str, repo:str):
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Error fetching commits")
    
    return response.json()