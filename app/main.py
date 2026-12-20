from fastapi import FastAPI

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

@app.get('/health')
def health_check():
    return{
        'status':'healthy'
    }


