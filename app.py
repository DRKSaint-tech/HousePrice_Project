from flask import Flask, render_template, request
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the model
MODEL_PATH = 'model/house_price_model.pkl'
model = None

def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
    else:
        print(f"Model file not found at {MODEL_PATH}. Please train the model first.")

with app.app_context():
    load_model()

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    error = None
    
    if request.method == 'POST':
        if not model:
            load_model()
            if not model:
                return render_template('index.html', error="Model not loaded. Please contact administrator.")
        
        try:
            # Get data from form and validate
            # Features: ['OverallQual', 'GrLivArea', 'TotalBsmtSF', 'GarageCars', 'FullBath', 'YearBuilt']
            
            form_data = request.form
            
            overall_qual = int(form_data.get('OverallQual', 5))
            gr_liv_area = int(form_data.get('GrLivArea', 1500))
            total_bsmt_sf = int(form_data.get('TotalBsmtSF', 1000))
            garage_cars = int(form_data.get('GarageCars', 2))
            full_bath = int(form_data.get('FullBath', 2))
            year_built = int(form_data.get('YearBuilt', 2000))

            # Basic Validation (optional, but good for robustness)
            if overall_qual < 1 or overall_qual > 10:
                raise ValueError("Overall Quality must be between 1 and 10")
                
            # Create input array
            features = np.array([[overall_qual, gr_liv_area, total_bsmt_sf, garage_cars, full_bath, year_built]])

            # Predict
            pred_value = model.predict(features)[0]
            prediction = f"${pred_value:,.2f}"

        except ValueError as ve:
            error = f"Invalid Input: {ve}"
        except Exception as e:
            error = f"Error: {e}"

    return render_template('index.html', prediction=prediction, error=error)

if __name__ == '__main__':
    # During development, we might not have the model yet, which is fine.
    app.run(debug=True)
