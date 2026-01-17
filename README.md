# House Price Prediction System

A machine learning powered web application to predict house prices based on property features.
Built with Flask, Scikit-Learn, and Python.

## Project Structure

```
/
├── app.py                  # Flask Web Application
├── requirements.txt        # Python Dependencies
├── Procfile                # Render Deployment Configuration
├── README.md               # Documentation
├── model/
│   ├── train.csv           # Dataset
│   ├── model_building.ipynb # Model Training Notebook
│   └── house_price_model.pkl # Trained Model (Generated)
├── static/
│   └── style.css           # CSS Styling
└── templates/
    └── index.html          # HTML Template
```

## Setup & Installation

1. **Clone the repository** (or download the files).
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Train the Model**:
   Run the notebook to generate `house_price_model.pkl`.

   ```bash
   jupyter nbconvert --to python --execute model/model_building.ipynb
   ```

   _Note: This will download the dataset (if not present) and save the trained model to `model/house_price_model.pkl`._

4. **Run the Application Locally**:
   ```bash
   python app.py
   ```
   Open your browser and navigate to `http://127.0.0.1:5000`.

## Deployment (Render.com)

1. Create a new **Web Service** on [Render.com](https://render.com).
2. Connect your GitHub repository containing this project.
3. Configure the service:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt && python -m jupyter nbconvert --to python --execute model/model_building.ipynb`
     _(Note: We convert and execute the notebook to train the model during build)_
   - **Start Command**: `gunicorn app:app`
4. Click **Deploy Web Service**.

## Features

- Predicts house prices based on:
  - Overall Quality
  - Living Area
  - Basement Area
  - Garage Cars
  - Full Bathrooms
  - Year Built
- Interactive Web GUI with glassmorphism design.
