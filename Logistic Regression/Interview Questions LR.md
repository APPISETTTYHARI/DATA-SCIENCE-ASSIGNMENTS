# **Interview Question`s**

##### What is the difference between precision and recall?

Precision: Focuses on the accuracy of positive predictions (how many predicted positives are correct)



Recall: Focuses on the completeness of positive predictions (how many actual positives are captured)



Formula:



Precision = (True Positives / All Predicted Positives)



Recall = (True Positives / All Actual Positives)



##### What is cross-validation, and why is it important in binary classification?

Cross-validation is a technique used to evaluate the performance of a model by splitting the dataset into multiple subsets (or "folds"). The model is trained on some folds and tested on the remaining fold, rotating until all folds have been used for testing.



Importance in Binary Classification:



Reliable Performance Metrics: It ensures the evaluation metrics (like accuracy, precision, recall) are reliable by reducing the risk of overfitting or underfitting.



Better Generalization: Validates the model's ability to perform well on unseen data.



Utilizes Data Efficiently: All data points are used for both training and testing, maximizing the use of limited datasets.



Model Selection: Helps compare and select the best-performing model or hyperparameters.



Common Method: K-Fold Cross-Validation, where the data is split into k folds, and the process is repeated k times.

