from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class PasswordRequest(BaseModel):
    password: str

def check_strength(password):

    score = 0
    issues = []

    if len(password) >= 8:
        score += 1
    else:
        issues.append("Password too short")

    if any(c.isupper() for c in password):
        score += 1
    else:
        issues.append("Add uppercase letters")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        issues.append("Add numbers")

    if any(c in "!@#$%^&*" for c in password):
        score += 1
    else:
        issues.append("Add special characters")

    if score <= 1:
        strength = "Weak"
    elif score == 2 or score == 3:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, issues

@app.post("/check-password")
def check(req: PasswordRequest):

    strength, issues = check_strength(req.password)

    return {
        "strength": strength,
        "issues": issues
    }