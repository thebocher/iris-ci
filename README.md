# Iris species predictor

## Run the class demo

From this project folder in PowerShell, start the app with the prepared environment.

```powershell
.\.venv\Scripts\streamlit.exe run app/app.py
```

If the virtual environment is already active, the assignment command is `streamlit run app/app.py`. Open the local address printed in the terminal. Click **Predict** with the default values, then try a second flower and click **Predict** again.

| Sepal length (cm) | Sepal width (cm) | Petal length (cm) | Petal width (cm) | Predicted species |
| ---: | ---: | ---: | ---: | --- |
| 5.1 | 3.5 | 1.4 | 0.2 | Setosa |
| 7.0 | 3.2 | 4.7 | 1.4 | Versicolor |
| 6.3 | 3.3 | 6.0 | 2.5 | Virginica |

## Walk through a prediction

1. In `app/app.py`, show how the four inputs become `[sepal_length, sepal_width, petal_length, petal_width]` when **Predict** is clicked. Each position must match its training column. Swapping two measurements changes what the classifier receives.
2. In `app/predict.py`, show how `[features]` turns four measurements into one row with four columns. The classifier expects a collection of flowers, even for one prediction.
3. Show `model.joblib` in the project root. It holds the fitted logistic regression model produced by `train_model.py`. The app loads its learned parameters, calls `model.predict()`, then looks up the returned label in the Iris species names.

## Set up on another computer

Copy the project files, including `model.joblib`. On Windows with Python 3.14, run these commands from the copied project folder.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\streamlit.exe run app/app.py
```
