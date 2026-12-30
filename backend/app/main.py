from fastapi import FastAPI

app = FastAPI(
    title="AWS Cost Detective API",
    description="AI-powered AWS cloud cost optimization platform. Analyzes your AWS spend, detects waste, and delivers actionable recommendations.",
    version="1.0.0",
)


@app.get("/")
def root() -> dict:
    return {
        "app": "AWS Cost Detective",
        "version": "1.0.0",
        "status": "running",
        "message": "Welcome to AWS Cost Detective API. Visit /docs for the interactive API reference.",
    }


@app.get("/health")
def health() -> dict:
    return {
        "status": "healthy",
        "service": "aws-cost-detective-backend",
    }
