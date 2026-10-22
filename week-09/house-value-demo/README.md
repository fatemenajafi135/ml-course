# California House Value Estimator

Predicts the median house value of a California census block group from 8 features. A Random Forest inside a scikit-learn Pipeline reaches a test RMSE of 0.544 ($54,400) against 0.746 for a Linear Regression baseline, and is served through a small Streamlit app.

<!-- After deploying, add the link here: [Live demo](https://...) -->

![App screenshot](images/app.png)

## Problem

Given the basic facts about a neighborhood (income, house age, size, location), estimate what its houses are worth. This is a regression problem and a compact example of taking a model from a notebook to something other people can run.

## Data

- **Source:** the California Housing dataset, loaded with `sklearn.datasets.fetch_california_housing` (1990 US census).
- **Size:** 20,640 block groups, split 80/20 into 16,512 for training and 4,128 for testing (`random_state=42`).
- **Features:** `MedInc`, `HouseAge`, `AveRooms`, `AveBedrms`, `Population`, `AveOccup`, `Latitude`, `Longitude`.
- **Target:** median house value, in units of $100,000. Values are capped at 5.0 ($500,000).

## Approach

1. One `Pipeline`: median imputation, standard scaling, then the model. The whole Pipeline is saved, so the app feeds it raw inputs and never repeats preprocessing by hand.
2. Two candidates compared with 5-fold cross-validation on the training set only: Linear Regression (baseline) and a Random Forest (100 trees, `max_depth=10`).
3. The test set is used once, at the end, to report the final numbers.
4. `max_depth=10` and `compress=3` keep `model.joblib` at 3.4 MB. Without the depth limit the file is about 145 MB, over GitHub's 100 MB limit.

## Results

| Model                        | CV RMSE | Test RMSE | Test R² |
|------------------------------|---------|-----------|---------|
| Linear Regression (baseline) | 0.721   | 0.746     | 0.576   |
| Random Forest (final)        | 0.540   | 0.544     | 0.774   |

RMSE is in units of $100,000. All numbers are produced by `train.py` and stored in `models/metrics.json`.

![Predicted vs actual](images/predicted_vs_actual.png)

![Feature importance](images/feature_importance.png)

## How to run

Tested with Python 3.13.

```bash
git clone https://github.com/<username>/<repo>.git
cd <repo>/house-value-demo
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

streamlit run app.py                    # the web app
python predict.py                       # predictions for data/sample_houses.csv
python predict.py my_houses.csv         # or for your own CSV
python train.py                         # retrain and regenerate models/ and images/
```

`models/model.joblib` was created with the scikit-learn version pinned in `requirements.txt`. Loading it with a different version can warn, fail, or silently change results, so keep the pins.

## Project structure

```
house-value-demo/
├── README.md
├── requirements.txt
├── .gitignore
├── train.py              trains, evaluates, saves the model, metrics and figures
├── app.py                Streamlit app
├── predict.py            command line predictions for a CSV
├── models/
│   ├── model.joblib      the full fitted Pipeline
│   └── metrics.json      numbers shown in this README and in the app sidebar
├── data/
│   └── sample_houses.csv eight real test rows for predict.py
└── images/               figures used in this README
```

## Limitations and next steps

- **The $500,000 cap.** 4.5% of test block groups sit exactly at the cap. On those the RMSE is 1.17, against 0.50 on the rest, and the model's mean prediction for them is 4.2 instead of 5.0. Expensive areas are underestimated, and the app says so when a prediction is high.
- **Old data.** The 1990 census says nothing about today's prices, and the model cannot predict beyond the range of values it was trained on.
- **Coarse geography.** Block groups are neighborhoods, not individual houses, so the estimate is for a typical house in the area.
- **Next steps.** Tune the Random Forest with `RandomizedSearchCV`, try gradient boosting, and add features such as distance to the coast.

## Author

Built as the Week 9 reference example for the `ml-course`.
