##### **1.What are the key hyperparameters in KNN?**

**K-Nearest Neighbors (KNN) relies on a few core hyperparameters that significantly influence its performance in classification or regression tasks.**

Hyperparameter Description

n\_neighbors  = Number of nearest neighbors to consider for classification/regression

weights	= Uniform (equal weight) or distance-based weighting

metric	= Distance metric to use (e.g., Euclidean, Manhattan, Minkowski)

algorithm = Algorithm used to compute neighbors (auto, ball\_tree, kd\_tree, brute)

leaf\_size = Leaf size passed to BallTree or KDTree

Choosing optimal n\_neighbors and the right metric is key to improving model performance.


Primary Hyperparameters
---

The number of neighbors (k) determines how many closest data points influence a prediction; small k values risk overfitting, while large ones may cause underfitting. The distance metric, such as Euclidean (default) or Manhattan, measures similarity between points, with Minkowski often used as a general form where p=2 for Euclidean.



###### ​Weighting and Algorithm

Weights can be 'uniform' for equal neighbor influence or 'distance' to prioritize closer points. The algorithm parameter selects search methods like 'auto', 'ball\_tree', or 'kd\_tree' for efficiency on large datasets.



###### ​Tuning Tips

Hyperparameters like leaf\_size (for tree-based searches) and p (Minkowski power) are tuned via grid search or cross-validation to balance bias and variance. Optimal values depend on dataset size and noise levels.



##### 2.What distance metrics can be used in KNN?

Hamming Distance The choice of distance metric affects how neighbors are defined and ultimately impacts the classification accuracy.
K-Nearest Neighbors (KNN) supports various distance metrics to measure similarity between data points.

###### 

###### Common Metrics:

\- Euclidean distance: straight-line distance, ideal for continuous, normalized numerical data.

&nbsp; Formula: sqrt(sum((x\_i - y\_i)^2))

\- Manhattan distance: sums absolute differences, good for grid-like or high-dimensional data with outliers.

&nbsp; Formula: sum(|x\_i - y\_i|)

###### 

###### Advanced Options:

\- Minkowski distance: generalizes others (p=1: Manhattan, p=2: Euclidean).

&nbsp; Formula: (sum(|x\_i - y\_i|^p))^(1/p)

\- Hamming distance: counts differing positions, for categorical/binary data.



###### Specialized Metrics:

\- Cosine distance: angular similarity for text/sparse high-dimensional data.

&nbsp; Formula: 1 - (x·y)/(||x|| ||y||)



Note: scikit-learn defaults to 'minkowski' metric.




​

