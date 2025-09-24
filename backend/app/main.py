from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from jose import jwt, JWTError

from .settings import settings
from .db import SessionLocal, Base, engine
from .models import User, Vehicle
from .auth import hash_password, verify_password, create_token, ALGO

app = FastAPI(title=settings.project_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.allowed_origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def get_db():
    async with SessionLocal() as s:
        yield s

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

class SignupIn(BaseModel):
    email: str
    password: str

@app.post("/auth/signup")
async def signup(data: SignupIn, db: AsyncSession = Depends(get_db)):
    user = (await db.execute(select(User).where(User.email == data.email))).scalar_one_or_none()
    if user:
        raise HTTPException(status_code=400, detail="Email already registered")
    u = User(email=data.email, password_hash=hash_password(data.password))
    db.add(u); await db.commit()
    return {"ok": True}

class LoginIn(BaseModel):
    email: str
    password: str

@app.post("/auth/login")
async def login(data: LoginIn, db: AsyncSession = Depends(get_db)):
    user = (await db.execute(select(User).where(User.email == data.email))).scalar_one_or_none()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": create_token(str(user.id)), "token_type": "bearer"}

async def require_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing token")
    token = authorization.split()[1]
    try:
        payload = jwt.decode(token, settings.api_jwt_secret, algorithms=[ALGO])
        return payload["sub"]
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

class VehicleIn(BaseModel):
    unit_no: str
    vin: str | None = None
    make: str | None = None
    model: str | None = None
    year: int | None = None

@app.get("/vehicles")
async def list_vehicles(db: AsyncSession = Depends(get_db), user=Depends(require_user)):
    rows = (await db.execute(select(Vehicle))).scalars().all()
    return rows

@app.post("/vehicles")
async def create_vehicle(v: VehicleIn, db: AsyncSession = Depends(get_db), user=Depends(require_user)):
    obj = Vehicle(**v.model_dump())
    db.add(obj); await db.commit(); await db.refresh(obj)
    return obj
