import os
import string
import random
from datetime import datetime, timezone

import boto3
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from mangum import Mangum
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="URL Shortener")

TABLE_NAME = os.environ.get("TABLE_NAME", "urls")
dynamodb = boto3.resource("dynamodb", region_name=os.environ.get("AWS_REGION", "us-east-1"))
table = dynamodb.Table(TABLE_NAME)


class ShortenRequest(BaseModel):
    url: HttpUrl


class ShortenResponse(BaseModel):
    short_id: str
    short_url: str
    original_url: str


def generate_short_id(length: int = 6) -> str:
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


@app.post("/shorten", response_model=ShortenResponse)
def shorten_url(body: ShortenRequest, request: Request):
    short_id = generate_short_id()
    original = str(body.url)

    table.put_item(
        Item={
            "short_id": short_id,
            "original_url": original,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
    )

    base_url = f"{request.url.scheme}://{request.url.netloc}"
    return ShortenResponse(
        short_id=short_id,
        short_url=f"{base_url}/{short_id}",
        original_url=original,
    )


@app.get("/{short_id}")
def redirect_to_url(short_id: str):
    result = table.get_item(Key={"short_id": short_id})
    item = result.get("Item")
    if not item:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=item["original_url"], status_code=301)


@app.get("/health")
def health():
    return {"status": "ok"}


# AWS Lambda handler via Mangum
handler = Mangum(app)
