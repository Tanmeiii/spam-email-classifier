## Spam Email Classifier
Machine learning-based spam detection system that classifies emails as Spam or Ham (Not Spam) using Natural Language Processing (NLP) and Support Vector Machine (SVM). The model analyzes email subject and content after text preprocessing and TF-IDF vectorization to accurately detect unwanted messages.

## Features 
1. Spam Detection
2. Email Classification
3. Text Preprocessing Pipeline
4. TF-IDF Feature Extraction
5. SVM-based Classification
6. Batch Prediction using JSON Input
7. Terminal-based Output

## Tech Stack
- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- BeautifulSoup
- Machine Learning

## Model Description
* Trained and optimized a Support Vector Machine (SVM) classifier for spam detection
* Performed text preprocessing including:
    1. Lowercase conversion
    2. Punctuations, HTML and URLs removal
    3. Stopword removal
    4. Stemming
* Applied TF-IDF Vectorization for feature extraction
* Encoded spam and ham labels for supervised learning
* Evaluated model using Accuracy Score and Confusion Matrix
* Exported trained SVM model and TF-IDF vectorizer as .pkl files
* Implemented JSON-based email testing system
* Built a lightweight terminal application for real-time email classification

## Project Setup
Clone the repository
```bash
git clone https://github.com/Tanmeiii/spam-email-classifier.git
```
Move into the project directory
```bash
cd spam-email-classifier
```
Install dependencies
```bash
pip install -r requirements.txt
```
Write the emails which you have to classify in emails.json

Run predictions.py 

## Folder Structure
```bash
EMAILCLASSIFICATION/
│
├── data/
│   ├── dataset.csv
│   ├── email_classification_svc.ipynb
│   └── emails.json
│
├── models/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── src/
│   ├── preprocess.py
│   └── predict.py
│
├── requirements.txt
│
└── README.md
```

## Author
GitHub: https://github.com/Tanmeiii