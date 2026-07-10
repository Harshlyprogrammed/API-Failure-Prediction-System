from fastapi import FastAPI, status
from pydantic import BaseModel, Field
import joblib

app = FastAPI(
    title="🚀 API Failure Prediction System",
    description="""
## Machine Learning Based API Failure Prediction

This API predicts whether an API server is operating safely or is at risk of failure.

### Features

- Predict API Health
- Confidence Score
- Root Cause Analysis
- Recommendations
- Logistic Regression Model

Developed by **Harsh Sharma**
""",
    version="1.0.0"
   
)

model = joblib.load("model.pkl")

class APIData(BaseModel):

    response_time: int = Field(
        ...,
        ge=50,
        le=5000,
        examples=[1800],
        description="API Response Time in milliseconds"
    )

    cpu: int = Field(
        ...,
        ge=0,
        le=100,
        examples=[90],
        description="CPU Utilization (%)"
    )

    memory: int = Field(
        ...,
        ge=0,
        le=100,
        examples=[92],
        description="Memory Utilization (%)"
    )

    rpm: int = Field(
        ...,
        ge=0,
        examples=[1400],
        description="Requests Per Minute"
    )

    error_rate: float = Field(
        ...,
        ge=0,
        le=1,
        examples=[0.30],
        description="API Error Rate"
    )

class PredictionResponse(BaseModel):
    status: str
    confidence: str
    reasons: list[str]
    recommendation: str

@app.get(
    "/",
    tags=["Home"],
    summary="Welcome"
)
def home():
    return {
        "project": "API Failure Prediction System",
        "developer": "Harsh Sharma",
        "model": "Logistic Regression",
        "accuracy": "98%",
        "version": "1.0.0",
        "documentation": "/docs"
    }

@app.get(
    "/health",
    tags=["System"],
    summary="Health Check"
)
def health():
    return {
        "status": "Running",
        "model_loaded": True,
        "model": "Logistic Regression"
    }

@app.post(
    "/predict",
    response_model=PredictionResponse,
    status_code=status.HTTP_200_OK,
    tags=["Prediction"],
    summary="Predict API Failure"
)
def predict(data: APIData):

    features = [[
        data.response_time,
        data.cpu,
        data.memory,
        data.rpm,
        data.error_rate
    ]]

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    confidence = round(max(probability) * 100, 2)

    if prediction == 0:
        status = "Safe"
    else:
        status = "Failure Risk"

    reasons = []

    if data.response_time > 1800:
        reasons.append("High Response Time")

    if data.cpu > 85:
        reasons.append("High CPU Usage")

    if data.memory > 85:
        reasons.append("High Memory Usage")

    if data.rpm > 1200:
        reasons.append("Heavy Traffic (High RPM)")

    if data.error_rate > 0.20:
        reasons.append("High Error Rate")

    if prediction == 1:
        recommendation = (
            "Scale server resources and investigate application performance."
        )
    else:
        recommendation = (
            "System is operating normally. Continue monitoring."
        )

    return {
        "status": status,
        "confidence": f"{confidence}%",
        "reasons": reasons,
        "recommendation": recommendation
    }