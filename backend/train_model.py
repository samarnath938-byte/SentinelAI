import pandas as pd

import joblib

from pathlib import Path

from features import extract_features

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import train_test_split

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"

MODEL_PATH = BASE_DIR / "models" / "phishing_model.pkl"

FEATURE_COLUMNS = [

"URLLength", "DomainLength", "IsDomainIP", "TLDLength",

"NoOfSubDomain", "NoOfObfuscatedChar", "ObfuscationRatio",

"NoOfLettersInURL", "LetterRatioInURL", "NoOfEqualsInURL",

"NoOfQMarkInURL", "NoOfAmpersandInURL",

"NoOfOtherSpecialCharsInURL", "SpacialCharRatioInURL", "IsHTTPS"

]

print("Loading dataset...")

df = pd.read_csv(DATA_PATH)

if "URL" not in df.columns or "label" not in df.columns:

 raise ValueError("Required URL or label column is missing.")

print("Extracting URL features...")

def safe_extract(url):
    try:
       return extract_features(url)
    except Exception:

       return None

extracted = df["URL"].fillna("").astype(str).map(safe_extract)

valid = extracted.notna()

df = df.loc[valid]

extracted = extracted.loc[valid]

X = pd.DataFrame(extracted.tolist(), columns=FEATURE_COLUMNS)

y = pd.to_numeric(df["label"], errors="coerce")
valid=y.notna()
X = X.loc[valid]
Y = y.loc[valid].astype(int)

valid = y.notna()

X = X.loc[valid]

y = y.loc[valid].astype(int)

if X.empty:

 raise ValueError("No valid training records.")

if not set(y.unique()).issubset({0, 1}):

 raise ValueError("Unexpected label values.")

print("Dataset shape:", X.shape)

print("Label distribution:")

print(y.value_counts())

X_train, X_test, y_train, y_test = train_test_split(

X, y, test_size=0.20, random_state=42, stratify=y

)

print("Training SentinelAI model...")

model = RandomForestClassifier(

n_estimators=100,

random_state=42,

n_jobs=-1,

class_weight="balanced"

)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")

print("Classification Report:")

print(classification_report(y_test, predictions))

print("Confusion Matrix:")

print(confusion_matrix(y_test, predictions))

MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

joblib.dump({"model": model, "features": FEATURE_COLUMNS}, MODEL_PATH)

print("SentinelAI model saved successfully!")