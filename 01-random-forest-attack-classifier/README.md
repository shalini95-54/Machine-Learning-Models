# Random Forest Attack Classifier

A machine learning project that uses the Random Forest algorithm to classify network traffic into normal traffic and different types of cyberattacks.

---

## 1. Project Overview

This project aims to identify and classify network traffic using a Random Forest Classifier.

The model classifies traffic into five categories: benign traffic and four different types of network attacks.

The objective is to explore how machine learning can help identify suspicious network activities through traffic-based features.

## 2. Problem Statement

Network traffic may contain malicious activities that can threaten the security of computer systems.

The goal of this project is to develop a machine learning classification model that can distinguish normal network traffic from different attack patterns based on network traffic features.

## 3. Dataset Information

The model uses a network traffic dataset named `ml_dataset.csv`.

### Dataset Summary

| Description | Details |
|---|---:|
| Total records | 540 |
| Original columns | 17 |
| Target column | `label` |
| Traffic categories | 5 |

### Class Distribution

| Class | Attack Type | Records |
|---|---|---:|
| benign | Normal Traffic | 315 |
| A1 | HTTP Directory Brute Force | 35 |
| A2 | Port Scan | 71 |
| A3 | SSH Brute Force | 72 |
| A4 | TCP SYN Flood | 47 |
| **Total** | | **540** |

### Dataset Features

The dataset contains the following columns:

- `window_start`
- `window_start_utc`
- `src`
- `pkts`
- `tcp`
- `udp`
- `icmp`
- `syn`
- `dports`
- `dsts`
- `mean_len`
- `http_reqs`
- `http_404`
- `http_uris`
- `ssh_fails`
- `ssh_users`
- `label`

The `label` column represents the traffic category.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Google Colab

## 5. Data Preprocessing

The following preprocessing steps were performed:

1. Separated input features and target labels.
2. Removed timestamp columns (`window_start`, `window_start_utc`).
3. Removed the source IP column (`src`) from model inputs.
4. Created additional features using existing network traffic information.
5. Split the dataset into training and testing sets.

### Train-Test Split

- Training data: 80% (432 records)
- Testing data: 20% (108 records)
- Random state: 42
- Stratification: Enabled

## 6. Feature Engineering

Three additional features were created to improve the model's ability to identify network traffic patterns.

| Feature | Description |
|---|---|
| `syn_ratio` | Ratio of SYN packets to total packets |
| `http_404_ratio` | Ratio of HTTP 404 responses to HTTP requests |
| `pkts_per_dport` | Average packets per destination port |

### Final Model Features

The model uses 16 features:

1. `pkts`
2. `tcp`
3. `udp`
4. `icmp`
5. `syn`
6. `dports`
7. `dsts`
8. `mean_len`
9. `http_reqs`
10. `http_404`
11. `http_uris`
12. `ssh_fails`
13. `ssh_users`
14. `syn_ratio`
15. `http_404_ratio`
16. `pkts_per_dport`

## 7. Model Implementation

The Random Forest algorithm was used for multi-class classification.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of estimators | 300 |
| Class weight | Balanced |
| Random state | 42 |
| Number of CPU jobs | -1 |

The model was trained using the training dataset and evaluated on the testing dataset.

## 8. Model Performance

### Evaluation Metrics

| Metric | Score |
|---|---:|
| Accuracy | 87.96% |
| Macro F1 Score | 0.8566 |

### Class-wise Classification Report

| Class | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| Benign | 0.89 | 0.90 | 0.90 |
| A1 | 0.83 | 0.71 | 0.77 |
| A2 | 0.72 | 0.93 | 0.81 |
| A3 | 1.00 | 0.87 | 0.93 |
| A4 | 1.00 | 0.78 | 0.88 |

The model achieved an accuracy of 87.96% on the test dataset.

## 9. Prediction

A custom prediction function, `predict_attack()`, was implemented to classify new network traffic samples.

It performs the required feature engineering, predicts the traffic category, and returns the prediction confidence.

### Example Prediction

- Predicted Class: A2
- Attack Type: Port Scan
- Confidence: 61.3%
  
## 10. Model Visualization

### Confusion Matrix

The confusion matrix compares actual traffic labels with predicted labels.
It helps identify correct classifications and misclassifications for each category.

![Random Forest Confusion Matrix](results/confusion_matrix.png)


## 11. Project Structure

```text
01-random-forest-attack-classifier/
│
├── README.md
├── 01_Random_Forest_Attack_Classifier.ipynb
├── requirements.txt
└── results/
    ├── confusion_matrix.png
    └── classification_report.txt
```

## 12. Future Improvements

- Improve recall for classes with lower performance.
- Perform hyperparameter tuning.
- Evaluate the model on additional unseen network traffic.
- Compare Random Forest with other classification algorithms.
- Explore further feature engineering techniques.

## 13. Key Learnings

Through this project, I explored:

- Data preprocessing and feature engineering.
- Multi-class classification using Random Forest.
- Handling class imbalance using balanced class weights.
- Model evaluation using accuracy, precision, recall and F1 score.
- Making predictions on new network traffic samples.

## 14. Author

**Machine Learning Models Repository**

This project is part of my machine learning learning journey.

## How to Use the Saved Model

The trained Random Forest model is saved using Joblib, allowing users to make predictions without training the model again.

### 1. Clone the Repository

```bash
git clone https://github.com/shalini95-54/Machine-Learning-Models.git
```

### 2. Navigate to the Project Folder

```bash
cd Machine-Learning-Models/01-random-forest-attack-classifier
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Prediction Script

```bash
python predict.py
```

The script loads the saved model (`random_forest_attack_model.joblib`), processes sample network traffic features, and predicts the traffic category.

### Example Output

```text
Predicted Class: benign
Attack Type: Benign (Normal Traffic)
Confidence: 87.81 %
```

*Note: The output above is an example from the development test. Actual predictions and confidence values depend on the input data.*

### Model Files

- `random_forest_attack_model.joblib` – Saved trained model and metadata.
- `predict.py` – Script for loading the model and making predictions.



---

*Note: The reported performance is based on a stratified train-test split of this dataset. Further validation on independent data is needed to assess generalisation to unseen network traffic.*
