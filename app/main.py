from fastapi import FastAPI
from app.routes import health,images

app = FastAPI(
    title='InfraScan API',
    description='AI-POWERED INFRASTRUCTURE INSPECTION PLATFORM',
    version='1.0.0'
)

@app.get('/')
def home():
    return {
        "message":"Welcome to InfraScan",
        "status":"running"
    }

app.include_router(health.router)
app.include_router(images.router)

