# 🏥 SurgiCalc AI Enterprise

AI-powered **Clinical Calculator & Surgical Decision Support Platform** for
**General Surgery, Orthopedics, Trauma, and Anesthesiology**

---

## 📌 Overview

**SurgiCalc AI Enterprise** is a modular clinical decision support system designed to assist surgeons, anesthesiologists, and medical researchers with perioperative risk assessment, trauma scoring, orthopedic measurements, and anesthesia dosing.

The platform integrates **clinical calculators, machine learning models, modern web interfaces, and scalable API services** to provide a comprehensive medical analytics environment.

This project is designed for:

* Clinical decision support
* Surgical risk analysis
* Perioperative medicine research
* Medical software development
* Healthcare AI experimentation

---

## 🚀 Features

### 🧮 Clinical Calculators

Includes expandable modules for:

**General Surgery**

* ASA Physical Status Classification
* Surgical Apgar Score
* Revised Cardiac Risk Index
* POSSUM / P-POSSUM

**Trauma**

* Glasgow Coma Scale (GCS)
* Injury Severity Score (ISS)
* Shock Index
* Trauma Injury Severity Score (TRISS)

**Orthopedics**

* Body Mass Index (BMI)
* Limb Length Discrepancy
* Bone Healing Index
* Pediatric Fracture Risk

**Anesthesiology**

* Ideal Body Weight
* Lean Body Weight
* Drug Dosage Calculators
* Oxygenation Index
* Parkland Fluid Formula

---

### 🤖 AI Prediction Models

Machine learning models for perioperative risk prediction:

* Surgical complication prediction
* ICU admission prediction
* Postoperative mortality estimation
* Length-of-stay prediction

Algorithms used:

* Logistic Regression
* Random Forest
* Gradient Boosting
* Neural Networks

---

### 🧠 Data Science & Analytics

* Synthetic surgical dataset generator
* Medical statistics modules (R)
* Survival analysis experiments
* Model evaluation pipeline

---

### 🌐 API & Platform

* **FastAPI clinical backend**
* **React surgical dashboard**
* **REST API endpoints**
* **CLI surgical calculator**
* **Docker containerization**
* **Kubernetes deployment templates**

---

## 🏗️ System Architecture

```
React Dashboard
        │
        ▼
FastAPI Clinical API
        │
 ┌──────┼─────────┐
 ▼      ▼         ▼
AI Models   Calculator Engine   Database
Python ML     C++ / Rust         PostgreSQL
        │
        ▼
Clinical Analytics (R)
```

---

## 📂 Project Structure

```
surgical-clinical-calculators

backend/
   api/
   routers/
   services/

ai_models/
   icu_mortality_model.py
   complication_model.py

clinical_calculators/
   surgery/
   trauma/
   orthopedics/
   anesthesia/

datasets/
   synthetic_surgical_dataset.csv

frontend/
   react-dashboard/

database/
   postgres_schema.sql

analytics/
   R_modules/

docker/
   docker-compose.yml

kubernetes/
   deployment.yaml

cli/
   surgical_cli.py

docs/
   architecture.md
   medical_formulas.md

tests/
   api_tests.py
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/rtx4070-m4/surgical-clinical-calculators.git
cd surgical-clinical-calculators
```

---

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn scikit-learn
```

---

### 3️⃣ Start Backend

```bash
uvicorn backend.api.main:app --reload
```

Open interactive API documentation:

```
http://localhost:8000/docs
```

---

## 🧪 Example API Usage

### Glasgow Coma Scale

```
GET /trauma/gcs?eye=4&verbal=5&motor=6
```

Response:

```json
{
 "GCS": 15
}
```

---

### Shock Index

```
GET /trauma/shock?hr=110&sbp=90
```

Response:

```json
{
 "shock_index": 1.22
}
```

---

## 📊 Example Dataset

Synthetic perioperative dataset used for ML experiments:

```
datasets/synthetic_surgical_dataset.csv
```

Fields:

| Variable     | Description                |
| ------------ | -------------------------- |
| age          | Patient age                |
| diabetes     | Diabetes status            |
| asa          | ASA score                  |
| complication | Postoperative complication |

---

## 🧪 Testing

Run API tests:

```bash
pytest tests
```

---

## 🐳 Docker Deployment

```bash
docker-compose up
```

---

## ☸️ Kubernetes Deployment

```
kubectl apply -f kubernetes/deployment.yaml
```

---

## 📚 Documentation

Additional documentation is available in:

```
docs/
```

Includes:

* System architecture
* Clinical formulas
* API documentation

---

## 🔬 Research Applications

This project can be used for:

* Surgical outcomes research
* Clinical risk modeling
* Healthcare AI prototyping
* Medical education

---

## ⚠️ Disclaimer

This software is intended for **research and educational purposes only**.
It is **not approved for clinical use** and should not replace professional medical judgment.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

Tanuj Chaudhary

---

## ⭐ Support the Project

If you find this project useful:

⭐ Star the repository
🍴 Fork the project
📢 Share with researchers and developers
