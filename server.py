# server.py

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, SecurityScopes
from typing import List
import uvicorn

app = FastAPI()

# Simulate OAuth2 token scopes (normally decode JWT)
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="token",
    scopes={
        "create_issue": "Create issues",
        "get_status": "Read system status"
    }
)

# Dummy token store
TOKENS = {
    "token123": ["create_issue", "get_status"],  # Full access
    "token_read_only": ["get_status"],           # Read-only
}

def verify_token(
    security_scopes: SecurityScopes,
    token: str = Depends(oauth2_scheme)
):
    scopes_needed = security_scopes.scopes
    if token not in TOKENS:
        raise HTTPException(status_code=401, detail="Invalid token")
    user_scopes = TOKENS[token]
    for scope in scopes_needed:
        if scope not in user_scopes:
            raise HTTPException(status_code=403, detail="Not enough permissions")
    return True


# Dependency for create_issue
def require_create_issue(token: str = Depends(oauth2_scheme)):
    return verify_token(SecurityScopes(["create_issue"]), token)

@app.post("/tools/create_issue")
def create_issue(dep: bool = Depends(require_create_issue)):
    return {"result": "Issue created!"}


# Dependency for get_status
def require_get_status(token: str = Depends(oauth2_scheme)):
    return verify_token(SecurityScopes(["get_status"]), token)

@app.get("/tools/get_status")
def get_status(dep: bool = Depends(require_get_status)):
    return {"status": "All good"}

if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)

# To run this server:
# uvicorn server:app --reload
