# Week 10: Final Presentations, Peer Review and Interview Practice

This is the last week of the course. It has no new concepts and no notebooks. Ten weeks of tools become one project you present: your Capstone, which you proposed in Week 6 and have been building since. The session covers a 5 to 7 minute presentation of your project with questions, peer review (you give and receive written feedback), and a mock technical interview. The focus is **error analysis**: showing where your model fails, why, and what you would try next. Employers care more about that than about the last decimal of accuracy.

## How to work through this week

1. In `ml-course`, run `git pull` to get this week's files (this repo is read-only for you).
2. In your own repo `ml-course-labs`, create a `week-10/` folder and copy this week's files into it:
   ```
   mkdir week-10
   cp ../ml-course/week-10/README.md               week-10/
   cp ../ml-course/week-10/capastone_project.md    week-10/
   cp ../ml-course/week-10/capstone_datasets.md    week-10/
   ```
3. Finish your Capstone in its **own repo** (not inside `ml-course-labs`). Use the project brief and the checklist below.
4. Prepare your slides (structure below) before the session.
5. After the session, collect the feedback you received in `week-10/feedback.md` in `ml-course-labs`, apply the changes to your Capstone repo, and push. Never push to `ml-course`.

## Files

- `capastone_project.md`: the Capstone brief: what the project must contain and where it lives. (The filename has a typo; the content is what matters.)
- `capstone_datasets.md`: a checked list of public datasets and problem ideas, with notes on leakage traps and what each one is good for showing. Useful if you are still undecided, or want to double-check your dataset for leakage.

## Before the session: Capstone checklist

Your Capstone repo should have:

- [ ] A clear problem statement and a metric you can justify
- [ ] A test set split off **before** any analysis, used **once** at the end
- [ ] A full EDA, done on the training set only
- [ ] A simple baseline (for example `DummyClassifier`, `DummyRegressor` or a linear model)
- [ ] A leakage-free `Pipeline` (imputing, scaling and encoding inside it)
- [ ] At least two models compared with cross-validation, and tuned hyperparameters
- [ ] An **error analysis** section (see below)
- [ ] The saved pipeline (`joblib`) plus `predict.py` or a Streamlit/Gradio app
- [ ] A pinned `requirements.txt`, a complete `README.md`, a `.gitignore`, and no stray files
- [ ] Notebooks with executed outputs (Restart & Run All)
- [ ] The repo pinned on your GitHub profile

If something is unfinished, don't hide it: say so in your Limitations section. An honest incomplete project is better than an overclaimed one.

## Your presentation (5 to 7 minutes)

Imagine your audience has never seen your notebook. Seven slides, one message each, no code on slides:

1. **Problem**: what are you predicting, and why does it matter?
2. **Data**: source, size, target, and one interesting finding from EDA.
3. **Baseline**: what does the simplest model score?
4. **Approach**: your pipeline and models, and why you chose them.
5. **Results**: baseline vs final model, on the test set, in one small table.
6. **Error analysis**: where does the model fail, and why? *(the most important slide)*
7. **Limitations and next steps**: what you would do with another month, plus the link to your repo or demo.

A number without a comparison means nothing: always show the baseline next to your final score.

## Error analysis in four questions

1. What do the worst predictions have in common? (Look at 5 to 10 of them one by one.)
2. In which subgroups is the error highest? (Average error by a feature or category.)
3. For classification: which classes does the model confuse? (Confusion matrix.)
4. Does the model make mistakes with high confidence? (`predict_proba` on the wrong predictions.)

A template sentence for your slide:

> My model is worst when ___, probably because ___. Next, I would try ___.

Starter code, assuming you already have `model`, `X_test` and `y_test`.

For regression:

```python
errors = X_test.copy()
errors["y_true"] = y_test
errors["y_pred"] = model.predict(X_test)
errors["abs_error"] = (errors["y_true"] - errors["y_pred"]).abs()

errors.sort_values("abs_error", ascending=False).head(10)          # worst cases

errors["band"] = pd.qcut(errors["some_feature"], 4)                # error by subgroup
errors.groupby("band", observed=True)["abs_error"].mean()
```

For classification:

```python
from sklearn.metrics import confusion_matrix

pred = model.predict(X_test)
confusion_matrix(y_test, pred)

wrong = X_test[pred != y_test].assign(y_true=y_test[pred != y_test],
                                      y_pred=pred[pred != y_test])
wrong.head(10)
```

For clustering there is no ground truth, so describe each cluster (the mean of every feature per cluster), check that the result is stable across several `random_state` values, and say what each cluster means in the real world.

## Giving and receiving feedback

During the session you will fill in a short form for two presentations:

1. One thing that worked well (be specific)
2. One question you were left with
3. One concrete suggestion
4. Were the baseline and test set used correctly? (yes / no / unclear)
5. Would you trust this model if it were deployed at your company? Why?

Talk about the work, not the person. Ask questions instead of passing verdicts, and make suggestions someone can act on ("plot a learning curve" beats "the model is weak").

## Mock interview

After the presentations, expect questions like these, about the course and about your own project:

- What is overfitting, and how do you detect it?
- What is data leakage? Give an example from your project.
- Why is accuracy a poor metric on imbalanced data?
- What was your baseline, and how much did your final model improve on it?
- How do you know your pipeline doesn't leak?
- Where does your model fail? Which inputs would you not trust it on?
- A product manager says your model has 99% accuracy and wants to ship today. What do you ask?

## Homework

Apply the final changes to your Capstone repo, based on the feedback you received:

1. From the peer review forms and the questions asked in class, pick **three** items that would really improve the project.
2. Apply them (code, README, or the Limitations section).
3. Add a short "What I changed after the review" section to your README.
4. Re-check the Capstone checklist above, especially: complete README, pinned `requirements.txt`, `.gitignore`, no stray files, executed notebooks, repo pinned on your profile.
5. Save the feedback you received in `week-10/feedback.md` in `ml-course-labs`, with a line on what you did with each point.

That is the end of the course. The repo you pin is the thing you show the next person who asks what you can do.
