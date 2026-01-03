from fastapi import FastAPI
from fastapi.responses import JSONResponse
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv
import requests

load_dotenv()

class IdentityData(BaseModel):
    email_verified: bool
    phone: str
    phone_verified: bool
    sub: str

class Identity(BaseModel):
    identity_id: str
    id: str
    user_id: str
    identity_data: IdentityData
    provider: str
    last_sign_in_at: datetime
    created_at: datetime
    updated_at: datetime

class AppMetadata(BaseModel):
    provider: str
    providers: List[str]

class User(BaseModel):
    id: str
    phone: str
    app_metadata: AppMetadata
    user_metadata: dict = {}
    identities: List[Identity]
    created_at: datetime
    updated_at: datetime
    is_anonymous: bool = False
    # Optional fields (can be null in some cases)
    email: Optional[str] = ""
    phone_confirmed_at: Optional[datetime] = None
    confirmation_sent_at: Optional[datetime] = None
    confirmed_at: Optional[datetime] = None
    phone_change_sent_at: Optional[datetime] = None
    last_sign_in_at: Optional[datetime] = None

class SMS(BaseModel):
    otp: str = Field(pattern=r"^\d{6}$")  # 6-digit OTP

class SendSMSHookPayload(BaseModel):
    user: User
    sms: SMS

app = FastAPI()

payload = {
    'api_token' : os.getenv('sms'),
    'Accept' : 'application/json',
    'Content-Type' : 'application/json',
    'sender_id' : 'TextLKDemo',
    'recipient' : '94787389913',
    'type' : 'plain',
    'message' : 'Hi.. welcome to our platform. thanks for register with us'
}


@app.post('/')
async def home():
    response = requests.post(
        "https://app.text.lk/api/http/sms/send",
        json=payload,
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
    )
    return JSONResponse(status_code=200, content={'data' : response})