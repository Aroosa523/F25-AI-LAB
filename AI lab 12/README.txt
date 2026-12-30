# Lab 12 — Iris Species Prediction with Flask

## Files
- `app.py`: Flask application; loads the existing model and makes predictions.
- `templates/index.html`: single-page form and result display.
- `requirements.txt`: Python packages.
- `model.pkl`: copy your already-trained Lab 11 model here.

## Important: add your existing Lab 11 model
Your Lab 11 training code saved the model as `iris_model.pkl` using `joblib.dump`.
Copy that exact trained file into this folder and rename the copy to:

`model.pkl`

Do not train the model again. Do not create an empty `model.pkl`.

## Run on Windows (Anaconda)
Open PowerShell in this folder and run:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -m pip install -r requirements.txt
& 'C:\Users\Admin\anaconda3\python.exe' app.py
```

Open the local address printed by Flask, usually `http://127.0.0.1:5000/`.

## Lab 11 mapping and feature order
- 0 = Iris-setosa
- 1 = Iris-versicolor
- 2 = Iris-virginica

Input feature order:
1. SepalLengthCm
2. SepalWidthCm
3. PetalLengthCm
4. PetalWidthCm

The app loads the saved model with joblib and does not retrain it.
