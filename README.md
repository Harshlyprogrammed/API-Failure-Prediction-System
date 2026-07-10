# 🚀 API Failure Prediction System

A Machine Learning-based API Failure Prediction System that predicts whether an API is operating safely or is at risk of failure using server performance metrics. The project combines **Machine Learning (Logistic Regression)** with **FastAPI** to provide real-time API health predictions through a REST API.

---

## 📌 Project Overview

Modern applications rely heavily on APIs, and unexpected API failures can lead to downtime, poor user experience, and financial loss. This project predicts potential API failures by analyzing key server performance metrics such as:

- Response Time
- CPU Usage
- Memory Usage
- Requests Per Minute (RPM)
- Error Rate

The trained Machine Learning model is deployed using FastAPI, allowing users to submit API performance metrics and instantly receive predictions along with confidence scores and recommendations.

---

## ✨ Features

- 📊 Synthetic dataset generation (5000 API log records)
- 🤖 Machine Learning model using Logistic Regression
- 📈 98% prediction accuracy
- ⚡ FastAPI REST API
- 📖 Interactive Swagger API documentation
- ✅ Input validation using Pydantic
- 🎯 Confidence score for each prediction
- 📝 Failure reason analysis
- 💡 Automatic recommendations

---

## 🛠️ Technologies Used

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.12 |
| Machine Learning | Scikit-learn |
| API Framework | FastAPI |
| Data Processing | Pandas |
| Model Storage | Joblib |
| Validation | Pydantic |
| API Testing | Swagger UI |
| IDE | Visual Studio Code |

---

## 📂 Project Structure

```text
API-Failure-Predictor/
│
├── api_logs.csv
├── dataset_generator.py
├── train_model.py
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/API-Failure-Predictor.git
```

### 2️⃣ Navigate to the Project

```bash
cd API-Failure-Predictor
```

### 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Git Bash**

```bash
source venv/Scripts/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Project

### Generate Dataset

```bash
python dataset_generator.py
```

### Train Machine Learning Model

```bash
python train_model.py
```

### Start FastAPI Server

```bash
uvicorn app:app --reload
```

---

## 🌐 API Documentation

After starting the server, open:

```
http://127.0.0.1:8000/docs
```

Swagger UI provides an interactive interface for testing the API.

---

## 📤 Sample Request

```json
{
  "response_time": 1900,
  "cpu": 90,
  "memory": 92,
  "rpm": 1400,
  "error_rate": 0.30
}
```

---

## 📥 Sample Response

```json
{
  "status": "Failure Risk",
  "confidence": "98.21%",
  "reasons": [
    "High Response Time",
    "High CPU Usage",
    "High Memory Usage",
    "Heavy Traffic (High RPM)",
    "High Error Rate"
  ],
  "recommendation": "Scale server resources and investigate application performance."
}
```

---

## 📊 Model Performance

| Metric | Value |
|---------|-------|
| Accuracy | 98.00% |
| Precision | 93.41% |
| Recall | 95.51% |
| F1-Score | 94.44% |

---


## 📷 Project Screenshots

### Swagger API

![Swagger](images/swagger-home.png)

### Input Data

![Inputs](images/input-values.png)

### Prediction Result

![Prediction](images/prediction-result.png)

### Model Evaluation

![Evaluation](images/model-evaluation.png)

---


## 🔮 Future Enhancements

- Deploy the project on a cloud platform
- Use real-world API monitoring datasets
- Compare multiple Machine Learning algorithms
- Add an interactive web dashboard
- Integrate with Prometheus and Grafana
- Email and SMS alert system
- Real-time API monitoring

---

## 👨‍💻 Developer

**Harsh Sharma**

B.Tech Computer Science Engineering (Data Science)

Lakshmi Narain College of Technology Excellence

---

## 📜 License

This project is developed for academic and educational purposes.