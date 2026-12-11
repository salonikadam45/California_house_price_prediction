# California House Price Prediction

A Machine Learning web application that predicts California house prices using **Linear Regression**. The model takes eight housing-related features as input and estimates the median house value.

## Live Demo

[California House Price Prediction – Try the Web Application](https://california-house-price-prediction-ax66.onrender.com)

## Project Overview

This project uses the California Housing dataset to build a regression model that predicts house values based on factors such as median income, house age, average rooms, population, and geographical location.

The trained model is integrated into a Flask web application, allowing users to enter housing details and receive a predicted house value.

## Features

- Predicts house prices using Linear Regression.
- Uses eight input features.
- Applies feature scaling before prediction.
- Provides a web interface using Flask.
- Includes a REST API endpoint for predictions.
- Deployed using Render.

## Input Features

| Feature | Description |
|---|---|
| MedInc | Median income in the area |
| HouseAge | Median house age |
| AveRooms | Average number of rooms |
| AveBedrms | Average number of bedrooms |
| Population | Population of the area |
| AveOccup | Average household occupancy |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |

## Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Matplotlib / Seaborn
- Flask
- HTML and CSS
- Git and GitHub
- Render

## Project Structure

```text
California_house_price_prediction/
│
├── app.py
├── regmodel.pkl
├── scaling.pkl
├── requirements.txt
│
├── templates/
│   └── home.html
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd California_house_price_prediction
```

### 2. Create a virtual environment

Using Conda:

```bash
conda create -p venv python=3.7 -y
conda activate ./venv
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

## API Testing Using Postman

The project also provides an API endpoint for making predictions.

**Endpoint:**

```text
POST http://127.0.0.1:5000/predict_api
```

**Request Body (JSON):**

```json
{
    "data": {
        "MedInc": 8.784,
        "HouseAge": 32,
        "AveRooms": 4.987,
        "AveBedrms": 2.091,
        "Population": 3200,
        "AveOccup": 3.043,
        "Latitude": 37.85,
        "Longitude": -122.24
    }
}
```

Select **Body → raw → JSON** in Postman before sending the request.

## Model Information

- **Problem Type:** Regression
- **Algorithm:** Linear Regression
- **Dataset:** California Housing Dataset
- **Input Features:** 8
- **Preprocessing:** Feature Scaling
- **Output:** Predicted median house value

The target variable in the original dataset is expressed in units of $100,000.

## Deployment

The Flask application is deployed on Render.

**Live Application:**  
https://california-house-price-prediction-ax66.onrender.com

## Future Improvements

- Compare Linear Regression with other regression algorithms.
- Improve model performance through hyperparameter tuning and feature engineering.
- Add visualizations for housing data and model predictions.
- Improve input validation and API error handling.
- Explore additional deployment and monitoring options.

## Author

**Saloni Nandkishor Kadam**

