from flask import Flask, request, render_template
import joblib

app = Flask(__name__)

# Load trained model & scaler
model = joblib.load("model/heart_model.pkl")
scaler = joblib.load("model/scaler.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input data from form as floats
        data = [float(x) for x in request.form.values()]

        # Scale the data
        final_data = scaler.transform([data])

        # Make prediction
        prediction = model.predict(final_data)[0]

        # Convert prediction to readable text
        result = "Heart Disease Risk" if prediction == 1 else "No Heart Disease"

        return render_template('index.html', prediction_text=result)
    
    except Exception as e:
        # Handle errors gracefully
        return render_template('index.html', prediction_text=f"Error: {e}")

if __name__ == "__main__":
    app.run(debug=False)
