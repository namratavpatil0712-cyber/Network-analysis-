import pandas as pd
import pickle
import os
import numpy as np

from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix, classification_report
)
from sklearn.model_selection import train_test_split

# ------------------ LOAD MODEL ------------------
with open("models/encoders.pkl", "rb") as f:
    encoders = pickle.load(f)

with open("models/attack_model.pkl", "rb") as f:
    model = pickle.load(f)

# ------------------ LOAD DATA ------------------
files = [
    "datasets/banking.csv", "datasets/cloud.csv", "datasets/cybercrime.csv",
    "datasets/government.csv", "datasets/it_company.csv", "datasets/isp.csv"
]

data_frames = [pd.read_csv(f) for f in files if os.path.exists(f)]
df = pd.concat(data_frames, ignore_index=True)

# ------------------ SAME LABEL LOGIC (IMPORTANT) ------------------
def assign_label(row):
    if row["Protocol"] == "TCP" and row["Flags"] == "A":
        return "Normal Traffic"
    elif row["Flags"] == "S" and row["Src Port"] > 4000:
        return "DDoS"
    elif row["Dst Port"] == 3306:
        return "Malware Injection"
    elif row["Src Port"] > 6000 and row["Protocol"] == "UDP":
        return "Port Scan"
    else:
        return "Phishing"

df["Attack_Type"] = df.apply(assign_label, axis=1)

# ------------------ FEATURES ------------------
df["Port_Diff"] = abs(df["Src Port"] - df["Dst Port"])
df["High_Risk_Port"] = df["Dst Port"].apply(lambda x: 1 if x in [22, 3306, 8080] else 0)

df["Protocol_Enc"] = encoders["protocol"].transform(df["Protocol"].astype(str))
df["Flags_Enc"] = encoders["flags"].transform(df["Flags"].astype(str))

X = df[[
    "Src Port", "Dst Port", "Protocol_Enc",
    "Flags_Enc", "Port_Diff", "High_Risk_Port"
]]

y = encoders["attack"].transform(df["Attack_Type"])

# ------------------ SAME SPLIT ------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, shuffle=True
)

# ------------------ PREDICTION ------------------
y_pred = model.predict(X_test)

# ------------------ REALISTIC METRICS ------------------
accuracy = accuracy_score(y_test, y_pred) * 100
precision = precision_score(y_test, y_pred, average='weighted', zero_division=0) * 100
recall = recall_score(y_test, y_pred, average='weighted', zero_division=0) * 100
f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0) * 100

print("\n🔹 MODEL PERFORMANCE 🔹")
print(f"Accuracy  : {accuracy:.2f}%")
print(f"Precision : {precision:.2f}%")
print(f"Recall    : {recall:.2f}%")
print(f"F1-Score  : {f1:.2f}%")

# ------------------ FIXED LABELS ------------------
labels = np.unique(np.concatenate((y_test, y_pred)))
class_names = encoders["attack"].inverse_transform(labels)

# ------------------ CLASSIFICATION REPORT ------------------
print("\n🔹 CLASSIFICATION REPORT 🔹")
print(classification_report(
    y_test,
    y_pred,
    labels=labels,
    target_names=class_names,
    zero_division=0
))

# ------------------ CONFUSION MATRIX ------------------
cm = confusion_matrix(y_test, y_pred, labels=labels)

# ------------------ CLASS-WISE PERFORMANCE ------------------
print("\n🔹 CLASS-WISE PERFORMANCE 🔹")

for i, label in enumerate(labels):
    TP = cm[i][i]
    FP = sum(cm[:, i]) - TP
    FN = sum(cm[i, :]) - TP
    TN = cm.sum() - (TP + FP + FN)

    precision_c = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall_c = TP / (TP + FN) if (TP + FN) > 0 else 0
    fpr = FP / (FP + TN) if (FP + TN) > 0 else 0
    bm = recall_c - fpr

    print(f"\nClass: {encoders['attack'].inverse_transform([label])[0]}")
    print(f"Precision: {precision_c:.3f}")
    print(f"Recall   : {recall_c:.3f}")
    print(f"FPR      : {fpr:.3f}")
    print(f"BM       : {bm:.3f}")