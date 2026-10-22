# Capstone Project

Your Capstone is one complete ML project, built in its **own new GitHub repo** (not inside `ml-course-labs`).

## What I expect

1. **Choose a dataset.** Pick one that interests you, with a clear target and a metric you can justify. Ideas are in `capstone_datasets.md`; check with me if you choose something else.
2. **Do all the work in a notebook.** I want the complete flow, with outputs saved (Restart & Run All):
   - problem statement and metric
   - train/test split before any analysis
   - full EDA
   - a baseline
   - a leakage-free `Pipeline`
   - model selection: at least two models compared with cross-validation, plus hyperparameter tuning
   - the test set used once, at the end
   - error analysis: where does the model fail, and why?
3. **Build a demo** with Streamlit, Gradio or a similar library, so someone can try your model without opening the notebook.
4. **Put everything in a new repo:** the notebook, the demo, the saved model, a pinned `requirements.txt`, a `.gitignore`, and a `README.md` with your results, a screenshot and your limitations. Pin the repo on your GitHub profile.
