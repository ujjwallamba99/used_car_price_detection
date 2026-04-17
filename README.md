# 🚗 Used Car Price Prediction System

An end-to-end **Machine Learning project** that predicts the resale price of used cars based on various features such as brand, fuel type, transmission, and more. The project includes model training, evaluation, and deployment using a **Streamlit web application** for real-time predictions.

---

## 📌 Project Overview

This project aims to build a reliable and production-ready system that estimates the price of used cars using advanced machine learning techniques. It ensures consistency between training and prediction pipelines for accurate real-world performance.

---

## ⚙️ Tech Stack

* **Programming Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn, XGBoost
* **Model:** XGBRegressor
* **Deployment:** Streamlit
* **Model Storage:** Joblib

---

## 📊 Features

* 🔍 Predicts used car prices based on user input
* ⚡ Real-time prediction through an interactive UI
* 🧠 Advanced model using XGBoost
* 🧹 Data preprocessing & feature engineering
* 🔄 Consistent training and inference pipeline
* 💾 Model saved and loaded using Joblib

---

## 🧪 Workflow

1. Data Collection & Cleaning
2. Exploratory Data Analysis (EDA)
3. Feature Engineering
4. Model Training (XGBoost)
5. Hyperparameter Tuning
6. Model Evaluation
7. Deployment using Streamlit

---

## 🚀 How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/used-car-price-prediction.git
cd used-car-price-prediction
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
├── model/
│   ├── car_price_model.joblib
│   ├── columns.pkl
│
├── app.py
├── requirements.txt
├── dataset.csv
└── README.md
```

---

## 📈 Model Performance

* Optimised using hyperparameter tuning
* Ensured consistent feature alignment
* Reduced prediction errors through preprocessing

*(Add RMSE / R² score here if available)*

---

## ⚠️ Challenges Faced

* Feature mismatch between training and prediction
* Same output issue due to incorrect input mapping
* Maintaining pipeline consistency

---

## 💡 Future Improvements

* Add multiple model comparison (Linear, Random Forest, etc.)
* Deploy on cloud (AWS / Render / Hugging Face)
* Add visualisations (feature importance, graphs)
* Improve UI/UX of the application

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📬 Contact

If you have any questions or suggestions, feel free to reach out!

---

⭐ If you like this project, don’t forget to star the repository!
