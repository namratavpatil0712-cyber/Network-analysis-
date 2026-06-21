import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# १. डेटा लोड करा (तुझी ५०० रेकॉर्ड्सची फाईल)
df = pd.read_csv('url_data.csv') 

# २. टेक्स्टला वैशिष्ट्यांमध्ये बदला
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['url'])
y = df['label']

# ३. डेटा स्प्लिट करा (८०% ट्रेनिंग, २०% टेस्टिंगसाठी)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ४. मॉडेल तयार करा
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# ५. अचूकता तपासा
predictions = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")

# ६. सिस्टीमसाठी सेव्ह करा
joblib.dump(model, 'url_model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')
print("✅ ML Model updated with 500 records!")