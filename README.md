# Credit Card Approval Prediction System

This project is a complete, production-style machine learning solution for reviewing credit card applications and estimating the likelihood of repayment failure. It includes a full data workflow for creating the training target, cleaning and transforming features, comparing several classifiers, and exposing the best model through a Flask-based web interface with a polished business dashboard.

---

## 🚀 Main Features

* **Data Preparation**: Removes duplicate applicant records and creates a binary target label (`TARGET=1` for accounts with serious delinquency, `TARGET=0` for accounts with healthy repayment behavior).
* **Exploratory Analysis**: Automatically generates visual reports for applicant demographics, income distribution, default rates, and correlation patterns.
* **Reusable Preprocessing**: Combines median or constant imputation, scaling, and one-hot encoding into a serialized Scikit-learn `ColumnTransformer` pipeline.
* **Model Comparison**: Evaluates four tuned classifiers with accuracy, precision, recall, F1-score, and ROC-AUC, and selects **Random Forest** as the leading model.
* **Interactive Dashboard**: Offers a side navigation panel that switches between the application form, model evaluation section, and dataset insight views, plus an animated approval gauge for result display.
* **Automated Build Process**: Uses a single build script, `build_assets.py`, to prepare datasets, train preprocessing steps, and fit the model on deployment.

---

## 📂 Project Structure

```
credit-card-approval-prediction/
│
├── .gitignore                  # Files excluded from version control (venv, raw CSVs, model weights)
├── README.md                   # Project documentation
├── requirements.txt            # Python package dependencies
├── runtime.txt                 # Target runtime for cloud deployment
├── render.yaml                 # Render deployment blueprint
├── build_assets.py             # End-to-end build automation script
├── app.py                      # Flask application entry point
│
├── data/
│   ├── raw/                    # Source application and credit history CSV files
│   └── processed/              # Merged dataset and evaluation result files
│
├── models/
│   ├── best_model.joblib       # Trained champion model weights
│   ├── best_model_name.txt     # Name of the deployed model
│   ├── feature_names.joblib    # Final processed feature names
│   └── preprocessor.joblib     # Fitted preprocessing pipeline
│
├── notebooks/                  # Experimental notebooks used during development
│
├── src/
│   ├── __init__.py
│   ├── utils.py                # Utilities for downloading raw datasets
│   ├── inspect_data.py         # Data quality and missing-value checks
│   ├── data_pipeline.py        # Target engineering and dataset merging
│   ├── data_preprocessing.py   # Train/test split and preprocessing setup
│   ├── train_models.py         # Hyperparameter tuning and performance evaluation
│   └── train_champion.py       # Lightweight training for production deployment
│
├── static/
│   ├── css/
│   │   └── style.css           # Styling for the dashboard interface
│   ├── js/
│   │   └── app.js              # Client-side form validation and panel switching
│   └── images/plots/           # Saved EDA and model comparison visuals
│
└── templates/
    ├── index.html              # Dashboard layout and application form
    └── result.html             # Prediction result and risk summary view
```

---

## 🛠️ Local Setup Instructions

Use the following steps to run the application on your own machine:

### 1. Clone the Repository
```powershell
git clone <your-repository-url>
cd credit-card-approval-prediction
```

### 2. Create a Virtual Environment
Create an isolated Python environment for the project:
```powershell
python -m venv venv
```
Activate it:
* **PowerShell**: `.\venv\Scripts\Activate.ps1`
* **Git Bash / Linux**: `source venv/bin/activate`
* **Command Prompt**: `venv\Scripts\activate.bat`

### 3. Install Required Packages
```powershell
pip install -r requirements.txt
```

### 4. Build the Project Assets
Download the source datasets, create the processed data files, fit the preprocessing pipeline, and train the deployment model:
```powershell
python build_assets.py
```

### 5. Launch the Web Application
Start the Flask development server:
```powershell
python app.py
```
Open **[http://127.0.0.1:5000](http://127.0.0.1:5000)** in your browser to access the dashboard.

---

## 📊 Model Tuning and Evaluation

Hyperparameter search was performed with **3-Fold Stratified Cross-Validation** to improve ROC-AUC, and the models were assessed on the held-out test set.

| Model Classifier | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression** | 57.89% | 13.66% | 48.48% | 0.2132 | 0.5501 |
| **Decision Tree** | 67.40% | 21.22% | 65.27% | 0.3203 | 0.7181 |
| **XGBoost** | 78.77% | 29.56% | 58.16% | 0.3920 | 0.7510 |
| **Random Forest (Champion)** | **80.44%** | **30.99%** | **53.96%** | **0.3937** | **0.7559** |

*Note: Because identifying risky applicants is important, high recall is valuable, yet the project also balances that with F1-score and ROC-AUC so the bank can avoid rejecting too many reliable customers.*

---

## 📈 Key Technical Insights

1. **Avoiding Windows path issues**: Running the project in a local virtual environment helps prevent the Windows Store Python path limitation from interfering with package installation.
2. **Handling class imbalance**: Class balancing settings such as `class_weight='balanced'` for Random Forest and `scale_pos_weight=7.5` for XGBoost reduce bias toward the majority class, which makes up about 88% of the dataset.
3. **Preventing data leakage**: The preprocessing pipeline is fitted only on the training set and then reused during inference, ensuring that information from the test set does not influence model training.
