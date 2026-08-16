from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from .database import Base, engine, SessionLocal
from .models import User

app = FastAPI(title="TestForge Demo Application")
Base.metadata.create_all(bind=engine)

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    role: str

def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/", response_class=HTMLResponse)
def index():
    return '''
    <!DOCTYPE html>
    <html>
      <body>
        <h1>TestForge Demo</h1>
        <form id="loginForm">
          <input id="email" placeholder="Email" />
          <input id="password" type="password" placeholder="Password" />
          <button id="loginButton" type="submit">Login</button>
        </form>
        <div id="result"></div>
        <script>
          document.getElementById("loginForm").addEventListener("submit", async (e) => {
            e.preventDefault();
            const response = await fetch("/api/login", {
              method: "POST",
              headers: {"Content-Type": "application/json"},
              body: JSON.stringify({
                email: document.getElementById("email").value,
                password: document.getElementById("password").value
              })
            });
            const data = await response.json();
            document.getElementById("result").innerText =
              response.ok ? "Login successful" : (data.detail || "Login failed");
          });
        </script>
      </body>
    </html>
    '''

@app.post("/api/register", response_model=UserResponse, status_code=201)
def register(body: RegisterRequest, db: Session = Depends(db_session)):
    if len(body.password) < 8:
        raise HTTPException(400, "Password must contain at least 8 characters")

    if db.query(User).filter(User.email == body.email.lower()).first():
        raise HTTPException(409, "User already exists")

    user = User(
        email=body.email.lower(),
        password=body.password,
        role="user"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@app.post("/api/login")
def login(body: LoginRequest, db: Session = Depends(db_session)):
    user = db.query(User).filter(User.email == body.email.lower()).first()
    if not user or user.password != body.password:
        raise HTTPException(401, "Invalid credentials")

    return {
        "token": f"demo-token-{user.id}",
        "user": {"id": user.id, "email": user.email, "role": user.role}
    }

@app.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    authorization: str | None = Header(default=None),
    db: Session = Depends(db_session)
):
    if not authorization or not authorization.startswith("Bearer demo-token-"):
        raise HTTPException(401, "Unauthorized")

    token_user_id = int(authorization.replace("Bearer demo-token-", ""))
    if token_user_id != user_id:
        raise HTTPException(403, "Forbidden")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    return user
