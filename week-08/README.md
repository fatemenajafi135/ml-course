# Week 8: Dimensionality Reduction, PCA, and Applications of Unsupervised Learning

This week keeps `y` out of the picture and turns from rows to columns: when a dataset has many features, visualization and modeling both get harder, and some of those features are often redundant. Covers PCA (Principal Component Analysis): the idea of finding directions of maximum variance, why principal components are new features rather than a selection of existing ones, why scaling always comes before PCA, `explained_variance_ratio_` and its cumulative sum, choosing the number of components by target variance (`n_components=0.90`) rather than a fixed number, and reconstruction (`inverse_transform`) to see exactly what PCA throws away. PCA is then connected to the K-Means clustering from week 7. The second half of the week asks new questions of the same tools, with no new algorithms: anomaly detection, color quantization, semi-supervised learning, and using unsupervised methods as a preprocessing step inside a `Pipeline`.

## How to work through this week

1. In `ml-course`, run `git pull` to get this week's files (this repo is read-only for you).
2. In your own repo `ml-course-labs`, create a `week-08/` folder.
3. Copy this week's README and notebooks into it:
   ```
   cp ../ml-course/week-08/README.md                    week-08/
   cp ../ml-course/week-08/01_pca_with_sklearn.ipynb    week-08/
   cp ../ml-course/week-08/02_applications.ipynb        week-08/
   ```
4. Open each notebook in order and choose **Restart & Run All**, so the outputs reflect your own execution.
5. Create your own homework notebook applying what this week covered (see below). This is your homework. It isn't handed to you.
6. Commit and push to `ml-course-labs` only and never push to `ml-course`.

## Notebook files

Two notebooks, meant to be run in order. The second builds on the first (its anomaly detection section reuses the reconstruction error from the first notebook's last part).

- `01_pca_with_sklearn.ipynb`: four parts, then exercises.
  - **Part 1:** PCA on a tiny synthetic 2-feature dataset, to build intuition for what a principal component is (the direction of maximum variance, found and drawn with `pca.components_`), the same data in the new axes, and keeping only PC1 to see the reconstruction error.
  - **Part 2:** PCA at scale on the Wine dataset (13 features). Starts with the scaling trap (unscaled PCA simply returns `proline`), then `StandardScaler`, reducing 13 features to 2 and visualizing the result, which original features PC1 weighs most heavily, `explained_variance_ratio_`, the cumulative curve, and choosing `n_components` by target variance.
  - **Part 3:** Wine without labels. `Scaling -> PCA -> K-Means`, choosing `k` with the elbow method and silhouette score, revealing the true classes at the very end (`adjusted_rand_score`), and comparing K-Means with PCA against K-Means on all 13 scaled features.
  - **Part 4:** Reconstruction, what PCA threw away. The reconstruction error for every number of components, and the loss made visible on the Digits images.
- `02_applications.ipynb`: the same K-Means, DBSCAN, and PCA from weeks 7 and 8, asked new questions.
  - **Anomaly detection:** one synthetic dataset with 6 planted anomalies and four tools (K-Means distance to the nearest centroid, DBSCAN noise points, Gaussian Mixture density, PCA reconstruction error), then choosing a threshold on Wine and inspecting why the top-scoring wine is unusual.
  - **Image segmentation:** color quantization of a sample photo with K-Means, treating each pixel as a sample with 3 features.
  - **Semi-supervised learning:** on Digits, with a budget of 50 labels. Labeling the first 50 images versus labeling the image closest to each of 50 K-Means centroids, then label propagation through each cluster.
  - **Unsupervised as preprocessing:** PCA before a classifier on Digits, and K-Means distances as new features for California Housing, inside a `ColumnTransformer` and tuned with `GridSearchCV`.

Imports are made where each tool is first used rather than all at the top, so each notebook doubles as a map of exactly which `sklearn` import a given technique needs. Each notebook ends with exercises.

## Homework

This week's homework uses a dataset with a relatively large number of features, chosen by you. Then:

1. A brief EDA, including a check of how many features the dataset has.
2. Scaling, followed by PCA.
3. A look at `explained_variance_ratio_`, and a choice of `n_components` you can justify.
4. A 2D visualization of the PCA-reduced data.
5. K-Means on the reduced data, with `k` chosen using the elbow method and silhouette score.
6. A comparison of clustering with PCA versus clustering without it.
7. A short written analysis answering: why did you scale before PCA? how many components did you keep, and why? what percentage of variance was retained? did PCA improve the clustering? are the components interpretable? what information might PCA have lost?

Create your own notebook `03_hw_pca.ipynb` in your `ml-course-labs` repo with your solution.
