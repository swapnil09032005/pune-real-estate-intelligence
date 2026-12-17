# 🏙️ Pune Real Estate Intelligence Platform

## 🚀 Live Application

**Explore the deployed application:**

[Open Pune Real Estate Intelligence Platform](https://pune-real-estate-intelligence-yymkn23ryh7efv2dzpy8z4.streamlit.app/)

### Data-Driven Property Price Prediction, Market Analytics & Society Recommendations

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interactive%20App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)

An end-to-end **Real Estate Data Science project focused on the Pune property market**, built to transform property data into meaningful insights for prospective homebuyers and real estate market researchers.

The platform brings together machine learning, exploratory data analysis, interactive visualizations, and content-based recommendation techniques in one Streamlit application.

Rather than simply predicting a property's price, the project aims to help users explore the market, understand property characteristics, compare residential societies, and make more informed decisions.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Key Objectives](#-key-objectives)
- [Application Features](#-application-features)
- [Recommendation Engine](#-recommendation-engine)
- [Machine Learning Approach](#-machine-learning-approach)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Running the Application](#-running-the-application)
- [Data and Model Assets](#-data-and-model-assets)
- [Limitations](#-limitations-and-disclaimer)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 🎯 Project Overview

Buying a property is a major financial decision. However, navigating a real estate market can be difficult because property prices vary significantly according to location, size, configuration, amenities, and surrounding infrastructure.

This project addresses some of these challenges through a unified, interactive real estate analytics platform.

The application provides three primary capabilities:

1. **Property Price Prediction** – Estimate property prices using a trained machine learning pipeline.
2. **Market Analysis** – Explore property-market patterns through interactive visualizations.
3. **Society Recommendation** – Discover residential societies similar to a selected society using multiple property and location-related characteristics.

The project uses Python for data processing and machine learning and Streamlit for delivering an interactive user experience.

## 🎯 Key Objectives

- Analyze Pune's residential real estate market.
- Develop a machine learning-based property price estimation system.
- Explore relationships between property characteristics and prices.
- Build an interactive real estate market analysis interface.
- Develop a content-based residential society recommendation system.
- Combine multiple similarity signals to improve recommendation relevance.
- Present data science results through an accessible web application.

---

## 🚀 Application Features

### 1. 🏠 Property Price Predictor

Estimate the approximate market price of a residential property based on its characteristics.

**Key capabilities:**

- Accept relevant property information as model inputs.
- Process inputs through a trained machine learning pipeline.
- Generate an estimated property price.
- Provide an interactive interface for exploring property valuation.

**Technology:** Scikit-learn, Pandas, NumPy and Joblib.

### 2. 📊 Real Estate Market Analysis

Explore the Pune property market through interactive charts and visual analysis.

**Key capabilities:**

- Explore property-market distributions.
- Analyze price-related patterns.
- Investigate property characteristics.
- Understand differences across market segments and locations.
- Interact with visualizations to explore the available data.

**Technology:** Pandas, Plotly, Matplotlib and Seaborn.

### 3. 🏘️ Residential Society Recommendation

Find residential societies that are similar to a selected society.

The recommendation engine uses multiple sources of information instead of relying on a single matching attribute.

**Recommendation signals include:**

- Property characteristics and price-related information.
- Available facilities and amenities.
- Nearby locations and landmarks.

The system combines similarity information to generate a ranked list of recommended societies.

**Technology:** TF-IDF, cosine similarity, Scikit-learn and NumPy.

---

## 🧠 Recommendation Engine

A key component of this project is the multi-signal residential society recommendation system.

Instead of recommending societies using only location or price, the system considers multiple dimensions of similarity.

### Similarity Components

| Component | Purpose |
|---|---|
| Facility Similarity | Measures similarity between society facilities and amenities. |
| Property Similarity | Compares property-related characteristics such as price details, BHK, property type, locality and carpet area. |
| Nearby Location Similarity | Compares nearby landmarks and surrounding locations. |

### Weighted Similarity

The recommendation system combines the similarity components using the following weighted formula:

\[
\text{Final Similarity} =
30S_1 + 20S_2 + 8S_3
\]

Where:

- \(S_1\) = Facility similarity.
- \(S_2\) = Property similarity.
- \(S_3\) = Nearby location similarity.

The combined scores are used to rank candidate societies.

**Important:** These weights represent the implemented recommendation scoring configuration. They are not statistical probabilities or guarantees that two societies are interchangeable.

### Performance-Oriented Optimization

The project uses a precomputed combined similarity matrix to avoid repeatedly calculating the same similarity scores during recommendation requests.

This helps reduce unnecessary computation and makes the recommendation interface more efficient.

---

## 🤖 Machine Learning Approach

The project includes a trained machine learning pipeline for property price estimation.

### Model Workflow

1. Collect and prepare property-related data.
2. Handle numerical and categorical features.
3. Apply appropriate preprocessing transformations.
4. Transform property inputs into the model's required feature representation.
5. Generate price estimates using the trained pipeline.

### Preprocessing

The model pipeline uses:

- Numerical feature imputation.
- Feature scaling.
- Categorical feature imputation.
- One-hot encoding for categorical variables.

The preprocessing steps are packaged with the trained estimator so that prediction-time inputs follow the same transformation workflow.

**Model artifact:** `pipeline.joblib`

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Application Framework | Streamlit |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Recommendation System | TF-IDF, Cosine Similarity |
| Data Visualization | Plotly, Matplotlib, Seaborn |
| Model Serialization | Joblib, Pickle |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
Capstone_Project_Real Estate/
│
├── Home.py
│
├── Pages/
│   ├── 1_Price_Predictor.py
│   ├── 2_Analysis_App.py
│   └── 3_Recommend_Society.py
│
├── datasets/
│   ├── cosine_sim_combined.pkl
│   ├── data_viz1.csv
│   ├── feature_text.pkl
│   └── location_df.pkl
│
├── df.pkl
├── pipeline.joblib
├── requirements.txt
├── .gitignore
└── README.md
```

### Important Files

| File | Description |
|---|---|
| `Home.py` | Main Streamlit application entry point. |
| `Pages/1_Price_Predictor.py` | Property price prediction interface. |
| `Pages/2_Analysis_App.py` | Real estate market analysis interface. |
| `Pages/3_Recommend_Society.py` | Residential society recommendation interface. |
| `pipeline.joblib` | Serialized preprocessing and prediction pipeline. |
| `df.pkl` | Supporting property dataset. |
| `datasets/cosine_sim_combined.pkl` | Precomputed combined similarity matrix. |
| `datasets/feature_text.pkl` | Supporting feature-text data. |
| `datasets/location_df.pkl` | Supporting location and recommendation data. |
| `requirements.txt` | Python dependency specifications. |

---

## ⚙️ Installation and Setup

Follow these instructions to run the project locally.

### Prerequisites

- Python installed on your system.
- Git installed on your system.
- Internet connection for installing dependencies.

### 1. Clone the Repository

```bash
git clone https://github.com/swapnil09032005/pune-real-estate-intelligence.git
```

### 2. Navigate to the Project Directory

```bash
cd pune-real-estate-intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run Home.py
```

The application should open in your default browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

---

## 📦 Data and Model Assets

The repository contains supporting datasets and serialized model artifacts required by the application.

These include:

- Property data used by the application.
- Precomputed similarity information.
- Feature-text and location-related data.
- The trained property price prediction pipeline.

Some serialized files are relatively large because they contain preprocessed data and model-related information.

**Note:** The application expects these files to remain at their existing relative paths. Renaming or moving them may cause runtime errors.

---

## ⚠️ Limitations and Disclaimer

- Predicted property prices are estimates generated by a machine learning model, not official property valuations.
- Actual market prices may differ due to negotiations, property condition, legal status, builder reputation, demand and other factors.
- Recommendation results depend on the available dataset and selected similarity weights.
- The quality of predictions and recommendations depends on the coverage, accuracy and freshness of the underlying data.
- The application is an educational and analytical project and should not be treated as financial, legal or investment advice.

---

## 🔮 Future Improvements

Potential improvements include:

- Integrating regularly updated real estate market data.
- Adding more detailed locality-level market intelligence.
- Improving model evaluation and generalization across localities.
- Introducing model explainability to understand price predictions.
- Adding interactive property comparisons.
- Improving recommendation evaluation using user feedback.
- Adding map-based property and locality exploration.
- Deploying the application for public access.

---

## 👨‍💻 Author

**Swapnil**

GitHub: [@swapnil09032005](https://github.com/swapnil09032005)

Project Repository: [Pune Real Estate Intelligence Platform](https://github.com/swapnil09032005/pune-real-estate-intelligence)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star on GitHub.

Feedback and suggestions for improvement are welcome.
