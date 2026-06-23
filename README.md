# Phishing Email Detection Model

A Machine Learning project built using Python and Scikit-learn to detect phishing emails based on textual content, suspicious keywords, and URL analysis.

## Features

- Detects phishing and legitimate emails
- Uses TF-IDF for text feature extraction
- URL detection and analysis
- Suspicious keyword detection
- Logistic Regression classifier
- Accuracy score evaluation
- Classification report
- Confusion matrix visualization

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Dataset Format

```csv
text,label
"Verify your account now",phishing
"Meeting at 5 PM",safe
```

## Run the Project

```bash
pip install -r requirements.txt
python phishing_detector.py
```

## Sample Output

- ⚠️ Phishing Email Detected
- ✅ Safe Email

## Project Structure

phishing-email-detector/
│
├── phishing_detector.py
├── emails.csv
├── requirements.txt
└── README.md

## Future Improvements

- Sender email analysis
- Domain reputation checking
- HTML email analysis
- Deep Learning models
- Larger datasets