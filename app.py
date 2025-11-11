from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model
model = pickle.load(open('model/trained_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get all input values from form
        values = [float(x) for x in request.form.values()]
        final_input = np.array([values])
        prediction = model.predict(final_input)[0]

        result = 'High Risk' if prediction == 1 else 'Low Risk'
    except:
        result = "Invalid input. Please enter numbers only."

    return render_template('result.html', prediction_text=f'Diabetes Risk: {result}')

if __name__ == "__main__":
    app.run(debug=True)