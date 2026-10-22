# Week 9: Model Deployment, Communication, and Portfolio

Until now every model lived inside a notebook and disappeared with the kernel. This week the trained model leaves the notebook: it is saved to a single file, run from a plain script, wrapped in a small web page, and presented to other people through a README and a GitHub profile. Covers `joblib` (`dump` and `load`), why the whole `Pipeline` is the thing to save rather than the bare model, `feature_names_in_` to keep inputs in the right shape, model file size and `compress`, locking library versions in `requirements.txt` and testing it in a clean environment, and a Streamlit app. The slides are short on purpose; the work happens in the notebook and in the demo project, which are walked through in the recorded coding session.

## How to work through this week

1. In `ml-course`, run `git pull` to get this week's files (this repo is read-only for you).
2. In your own repo `ml-course-labs`, create a `week-09/` folder.
3. Copy this week's README, the notebook, and the demo project into it:
   ```
   cp    ../ml-course/week-09/README.md              week-09/
   cp    ../ml-course/week-09/01_save_and_load.ipynb week-09/
   cp -r ../ml-course/week-09/house-value-demo       week-09/
   ```
4. Open `01_save_and_load.ipynb` and choose **Restart & Run All**. It creates `model.joblib` next to it. Do not commit that file: add the line `week-09/model.joblib` to the `.gitignore` of `ml-course-labs`.
5. Run the demo project (see below) and read its code and README side by side.
6. Follow the homework below in your **capstone repo**, not in `ml-course-labs`.
7. Commit and push to your own repos only and never push to `ml-course`.

Before the session, install the tools so the install does not eat class time:

```
pip install streamlit
```

## Files

- `01_save_and_load.ipynb`: seven parts, then a summary and exercises. Trains a small Pipeline (imputer, scaler, Random Forest) on the 8 raw California Housing columns, saves it with `joblib.dump`, loads it back and checks the predictions are identical, shows what goes wrong when only the last step is saved (RMSE goes from 0.54 to 1.91 with no error), uses `feature_names_in_` to build a valid input and shows a missing column being rejected, compares model file sizes with and without `compress` and with and without a depth limit, and prints the library versions as `==` lines for `requirements.txt`.
- `house-value-demo/`: a complete, finished example of what a capstone repo should look like. Predicts the median house value of a California census block group (Random Forest, test RMSE 0.544 against 0.746 for a Linear Regression baseline). It was checked by installing `requirements.txt` into a brand-new virtual environment.

  | File | What it does |
  |------|--------------|
  | `README.md` | The reference README: problem, data, approach, results with figures, how to run, project structure, limitations. Read it side by side with the checklist in the slides. |
  | `requirements.txt` | Every version pinned with `==`. |
  | `train.py` | Compares the two models with cross-validation, uses the test set once, saves the Pipeline, `metrics.json`, sample data and the figures. |
  | `predict.py` | Inference without a notebook: `python predict.py` for the bundled sample, or `python predict.py my_houses.csv`. |
  | `app.py` | The Streamlit app: sliders for the 8 features, a Predict button, and a warning that high estimates are probably too low. |
  | `models/` | `model.joblib` (the full fitted Pipeline, 3.4 MB) and `metrics.json`. |
  | `data/sample_houses.csv` | Eight real test rows for `predict.py`. |
  | `images/` | The screenshot and figures used in its README. |

  To run it:
  ```
  cd house-value-demo
  python -m venv venv
  source venv/bin/activate        # Windows: venv\Scripts\activate
  pip install -r requirements.txt

  python predict.py
  streamlit run app.py
  ```

The notebook's own `model.joblib` is not in this repo. It depends on the scikit-learn version of whoever created it, so everyone generates their own by running the notebook. The model inside `house-value-demo/models/` is the one exception: it is committed on purpose, together with a `requirements.txt` that pins the exact version it was built with (scikit-learn 1.9.0).

## Homework

Work in your capstone repo. If your capstone model is not ready yet, use a mini-project from an earlier week. Use `house-value-demo/` as the model of what the finished repo looks like.

1. Save your final model as a complete `Pipeline` with `joblib`, and keep the file under 100 MB.
2. Create a `requirements.txt` with locked versions (`==`), and test it by installing it in a fresh virtual environment.
3. Build a small app and put it online. A Streamlit app is the goal; if the interface was not covered in class, a working `predict.py` is enough.
4. Write a full README, including a screenshot and a link to the demo. Follow the section list from the slides, as in `house-value-demo/README.md`.
5. Pin the capstone repository on your GitHub profile.

Answer these in the Limitations section of the README, or in a separate file:

- Why did you save the whole Pipeline and not only the model?
- What can happen if someone runs your project with a different scikit-learn version?
- For which kinds of inputs is your model not reliable?
- If you had another month, where would you start improving it?
