# Capstone Dataset & Problem Ideas

A starting list for choosing your Capstone. Pick **one** and make it boringly well done: a correct process on a modest dataset beats a sloppy process on an impressive one.

You are free to use any source (UCI, OpenML, GitHub, Kaggle, or your own data). Everything below was picked because it is public, tabular, and fits what we covered in Weeks 1 to 9.

> A good Capstone is a **question**, not a dataset. "Which customers will cancel next month, and how many can we catch without annoying the ones who won't?" is a project. "Telco churn" is a file.

## 1. Is this dataset OK for a Capstone?

Check all of these before you commit:

- **Size**: roughly 1,000 to 50,000 rows. Under ~500 rows, cross-validation scores get noisy; over ~100,000 rows, you will spend the week waiting on your laptop (subsample while developing).
- **Features**: at least ~6, ideally a mix of numeric and categorical, so a `ColumnTransformer` actually has work to do.
- **A clear target** you can describe in one sentence, and a metric you can justify (Week 4: which error costs more?).
- **No obvious leakage**: no column that is the target in disguise, or that is only known after the outcome. See the "Watch out" column.
- **A license or terms you can cite.** Put the source link and citation in your README. Don't commit data you aren't allowed to redistribute; link to it and load it in code instead.
- **Nothing sensitive**: no personally identifying data, and think twice about datasets that predict things about people (credit, health, crime) without discussing fairness in your Limitations section.
- **Not already used in this course** (see below).

### Please avoid

| Dataset | Why |
|---|---|
| Iris, Digits, Wine (`load_wine`), Breast Cancer (`load_breast_cancer`), California Housing, Penguins, Titanic, Mall Customers | Already used in class or homework. UCI "Breast Cancer Wisconsin (Diagnostic)" is the same data as `load_breast_cancer`. |
| MNIST, Fashion-MNIST, CIFAR, any image or text dataset | Deep learning / NLP: out of scope for this course. |
| Boston Housing | Removed from scikit-learn for ethical reasons. |
| Mushroom (UCI 73) | Famous for being almost perfectly separable, so there is little to analyze. |
| Wine Quality (UCI 186) | Allowed, but it is very popular and shares a name with the Wine data from Weeks 4, 5, 7 and 8. Expect to be compared with many existing notebooks. |

## 2. How to load them

Pick whichever source your dataset lives on. All three work without a login.

**UCI** (via the `ucimlrepo` package):

```python
# pip install ucimlrepo
from ucimlrepo import fetch_ucirepo

data = fetch_ucirepo(id=45)        # Heart Disease; use the ID from the tables below
X = data.data.features
y = data.data.targets
```

Fallback if the package won't install: every UCI dataset page has a plain CSV at `https://archive.ics.uci.edu/static/public/<ID>/data.csv`, which holds features and targets together:

```python
import pandas as pd
df = pd.read_csv("https://archive.ics.uci.edu/static/public/45/data.csv")
```

**OpenML** (via scikit-learn, which you already have):

```python
from sklearn.datasets import fetch_openml
data = fetch_openml(data_id=42165, as_frame=True)   # Ames House Prices
X, y = data.data, data.target
```

OpenML downloads once and caches. If it hangs on a machine without an IPv6 route (as it did in Week 7), run the load cell with internet access before class.

**GitHub / seaborn sample data** (one line):

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv")
```

**Whichever you use**: save a local copy (`data/raw.csv`) the first time and note the download date in your README, so your project still runs if the source changes. Keep files well under GitHub's 100 MB limit (Week 9).

**Kaggle** is fine if you already use it, but it is not required, needs a login, and may not be reachable for everyone. Everything in the tables below avoids it, except the clearly marked Iran-focused datasets in section 6.

## 3. Classification

"Rows x features" are as listed on each source's page (features exclude the target).

### Health

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| Heart Disease | UCI 45 | 303 x 13 | `num` (0 to 4) | Original target has 5 levels; the common framing is binary (`num > 0`). Some missing values. Small: use repeated CV. |
| Heart Failure Clinical Records | UCI 519 | 299 x 12 | `death_event` | Very small. A good fit if you want to focus on Recall vs Precision. |
| Chronic Kidney Disease | UCI 336 | 400 x 24 | `class` | Many missing values across mixed types: a strong showcase for `SimpleImputer` + `ColumnTransformer`. |
| Early Stage Diabetes Risk | UCI 529 | 520 x 16 | `class` | Mostly yes/no symptom columns. Small. |
| Differentiated Thyroid Cancer Recurrence | UCI 915 | 383 x 16 | `Recurred` | Mostly categorical features; think about which error (missed recurrence vs false alarm) is worse. |
| Maternal Health Risk | UCI 863 | 1,013 x 6 | `RiskLevel` (3 levels) | Ordered classes: check whether the model confuses neighboring levels. |
| CDC Diabetes Health Indicators | UCI 891 | 253,680 x 21 | `Diabetes_binary` | Large: subsample while developing. Check class balance before choosing a metric. |

### Finance and business

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| Default of Credit Card Clients | UCI 350 | 30,000 x 23 | `Y` | Imbalanced. A natural fit for threshold tuning (Week 4 PR curve). |
| German Credit | OpenML 31 (`credit-g`) / UCI 144 | 1,000 x 20 | `class` | 70% majority class. UCI states the dataset "requires use of a cost matrix" (the two kinds of error are not equally costly): build that into your metric or threshold. |
| Bank Marketing | UCI 222 | 45,211 x 16 | `y` | **Leakage:** `duration` (call length) is only known after the call; UCI says to exclude it for a realistic model. Imbalanced. |
| Telco Customer Churn | OpenML 42178 | 7,043 x 20 | `Churn` | 73% "No". Good business framing: whom do you target with a retention offer? |
| Online Shoppers Purchasing Intention | UCI 468 | 12,330 x 17 | `Revenue` | Imbalanced session data. |
| In-Vehicle Coupon Recommendation | UCI 603 | 12,684 x 25 | `Y` | Almost all categorical: encoding practice. |
| Taiwanese Bankruptcy Prediction | UCI 572 | 6,819 x 95 | `Bankrupt?` | 95 financial ratios, many correlated (a natural place to use PCA from Week 8). Check how imbalanced it is. |

### Education

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| Predict Students' Dropout and Academic Success | UCI 697 | 4,424 x 36 | `Target` (3 classes) | Multiclass, mixed types. Read the confusion matrix: which class is hardest? |

### Industry and technology

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| AI4I 2020 Predictive Maintenance | UCI 601 | 10,000 x 6 | `Machine failure` | **Leakage:** `TWF`, `HDF`, `PWF`, `OSF`, `RNF` are the failure modes that define the label; drop them if you load the CSV. Imbalanced. The data is synthetic; say so in your README. |
| Spambase | UCI 94 | 4,601 x 57 | `Class` | All numeric word/character frequencies. A reliable first choice. |
| MAGIC Gamma Telescope | UCI 159 | 19,020 x 10 | `class` | All numeric; a good tree-ensemble comparison. |
| HTRU2 (pulsar candidates) | UCI 372 | 17,898 x 8 | `class` | Highly imbalanced; accuracy is meaningless here. |
| PhiUSIIL Phishing URL | UCI 967 | 235,795 x 54 | `label` | Large: subsample. Check your first baseline's score before deciding it is challenging enough. |

### Biology and agriculture

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| Dry Bean | UCI 602 | 13,611 x 16 | `Class` (7 types) | Seven classes, so the confusion matrix is the natural Error Analysis slide: find which pairs of bean types the model mixes up. |
| Rice (Cammeo and Osmancik) | UCI 545 | 3,810 x 7 | `Class` | Small, clean, binary. |
| Estimation of Obesity Levels | UCI 544 | 2,111 x 16 | `NObeyesdad` (7 levels) | The levels are based on BMI, which can be computed from `Height` and `Weight`: discuss whether that is leakage. UCI states that 77% of the data was generated synthetically (SMOTE), so say so in your README. |

## 4. Regression

| Dataset | Source | Rows x features | Target | Watch out for |
|---|---|---|---|---|
| Ames House Prices | OpenML 42165 (`house_prices`) | 1,460 x 80 | `SalePrice` | The Pipeline showcase: 38 numeric columns, many categorical, thousands of missing cells. Try a log-transformed target. |
| Real Estate Valuation (Taiwan) | UCI 477 | 414 x 6 | price per unit area | Tiny and clean: an easy start. |
| Concrete Compressive Strength | UCI 165 | 1,030 x 8 | strength | All numeric and compact. Compare a linear baseline against tree ensembles and see how big the gap is. |
| Combined Cycle Power Plant | UCI 294 | 9,568 x 4 | `PE` (energy output) | Only 4 features; very clean. Hard to show a deep Error Analysis, so pick this only if you add depth elsewhere. |
| Seoul Bike Sharing Demand | UCI 560 | 8,760 x 13 | `Rented Bike Count` | UCI's metadata marks `Functioning Day` as the target, which is wrong for this task: choose the target yourself. Hourly time data: a random split is optimistic; discuss it. |
| Bike Sharing (Washington D.C.) | UCI 275 | 17,389 x 13 | `cnt` | **Leakage:** `casual` + `registered` = `cnt`. Drop both, and drop the `instant` row counter. Time-ordered data. |
| Abalone | UCI 1 | 4,177 x 8 | `Rings` (age) | Classic, with a ceiling on how well it can be predicted, which is a good Limitations story. Can be framed as regression or classification. |
| Auto MPG | UCI 9 | 398 x 7 | `mpg` | Small; `horsepower` has missing values. Also in seaborn as `mpg`. |
| Energy Efficiency | UCI 242 | 768 x 8 | heating / cooling load | Two targets: choose one or compare. |
| Superconductivity | UCI 464 | 21,263 x 81 | `critical_temp` | 81 numeric features: feature importance and PCA are both meaningful here. |
| Student Performance | UCI 320 | 649 x 30 | `G3` (final grade) | **Leakage:** UCI notes `G3` is strongly tied to `G1` and `G2`. Try predicting `G3` without them and discuss what that changes. |
| Diamonds | seaborn-data CSV (GitHub) | ~54,000 x 9 | `price` | Large; mixed numeric and ordered categorical (`cut`, `color`, `clarity`). Prices span a wide range: try a log target. |
| Forest Fires | UCI 162 | 517 x 12 | `area` | UCI notes the target is "very skewed towards 0" (the original authors modeled `ln(x+1)` of it). Expect weak results; choose it only for an "honest about limits" project. |

## 5. Clustering and exploratory projects

Your Capstone needs an evaluation story. With no labels that is harder, so **check with the instructor before choosing a clustering-only project.** A safe pattern: cluster without the label, profile the clusters, then reveal a held-out column (as we did with penguins in Week 7).

| Dataset | Source | Rows x features | Idea | Watch out for |
|---|---|---|---|---|
| Wholesale Customers | UCI 292 | 440 x 7 | Segment customers by annual spend per product category | Skewed spending: try a log transform before scaling. |
| Online Retail | UCI 352 | 541,909 x 6 | Build **RFM** features (Recency, Frequency, Monetary value) per customer with `groupby`, then cluster | Transaction-level data: the feature engineering is the project. Large; subsample while developing. |
| Weekly Sales Transactions | UCI 396 | 811 x 106 | Cluster products by their weekly sales pattern | 106 columns of the same kind: PCA first. |
| Dry Bean, Online Shoppers, Obesity | (see above) | | Drop the label, cluster, then compare to it | Same leakage warnings as in section 3. |

## 6. Iran-focused data (not tested here)

Real-estate listings are the most common local datasets. I found these through search and **did not download or test them**, so treat the details as unverified. Both are on Kaggle (login required); read each page's license before using or redistributing.

- **House Price (Tehran, Iran)**, Kaggle, by user `mokar2001`: reported as about 3,479 listings with `Area`, `Room`, `Parking`, `Warehouse`, `Elevator`, `Address`, `Price`, `Price(USD)`. `Price(USD)` is just `Price` at a fixed rate, so drop it. `Address` is high-cardinality text: decide how to handle it.
- **Divar 2025 Real Estate Dataset**, Kaggle: described as 1M+ anonymized property ads from Divar. Large and text-heavy; subsample, and note the data belongs to its publisher.

If you collect your own data, say how, check the website's terms, and keep personal information out of the repo.

## 7. Pick by what you want to show

| If you want to show... | Consider |
|---|---|
| A clean, leakage-free Pipeline on messy data | Ames, Chronic Kidney Disease |
| Handling class imbalance and threshold choice | Credit Card Default, HTRU2, AI4I, Taiwanese Bankruptcy |
| Reading a confusion matrix | Dry Bean, Students' Dropout |
| Spotting and fixing leakage yourself | Bank Marketing, Bike Sharing, Student Performance, AI4I |
| Comparing a linear baseline with tree ensembles | Concrete, MAGIC, Superconductivity |
| Business framing | Telco Churn, Bank Marketing, Online Retail (RFM) |
| Honest limits | Abalone, Forest Fires |
| Using PCA or clustering as part of a larger project | Taiwanese Bankruptcy, Superconductivity, Wholesale Customers |

## 8. How this list was checked

On 2026-10-12, every entry's size, task, and target were read from the UCI API (`archive.ics.uci.edu/api/dataset?id=<ID>`) or the OpenML API, and the leakage and synthetic-data notes come from the datasets' own documentation. The datasets were **not** all downloaded and run end to end: sizes can differ slightly from the page (for example, the UCI page for Wine Quality says 4,898 rows, but its CSV has 6,497, red and white wines combined). Always check `df.shape` and `df.dtypes` yourself before you commit to a dataset, and tell the instructor if a link or ID has stopped working.

Sources and further browsing:

- [UCI Machine Learning Repository](https://archive.ics.uci.edu/)
- [OpenML datasets](https://www.openml.org/search?type=data)
- [seaborn-data (GitHub)](https://github.com/mwaskom/seaborn-data)
- [ucimlrepo on PyPI](https://pypi.org/project/ucimlrepo/)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
