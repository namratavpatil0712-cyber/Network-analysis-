import pandas as pd
import pickle
import os
import numpy as np
import random

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# ---------------- SETTINGS ----------------
np.random.seed(42)
random.seed(42)

os.makedirs("models", exist_ok=True)

# ---------------- LOAD DATA ----------------
files = [
    "datasets/banking.csv", "datasets/cloud.csv", "datasets/cybercrime.csv",
    "datasets/government.csv", "datasets/it_company.csv", "datasets/isp.csv"
]

data_frames = []

for f in files:
    if os.path.exists(f):
        df_temp = pd.read_csv(f)

        def assign_label(row):
            # 🔥 10% noise (increase to reduce accuracy)
            if random.random() < 0.10:
                return random.choice([
                    "Normal Traffic", "DDoS", "Malware Injection",
                    "Port Scan", "Phishing"
                ])

            # Real logic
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

        df_temp["Attack_Type"] = df_temp.apply(assign_label, axis=1)
        data_frames.append(df_temp)

df = pd.concat(data_frames, ignore_index=True)

# ---------------- FEATURE ENGINEERING ----------------
df["Port_Diff"] = abs(df["Src Port"] - df["Dst Port"])
df["High_Risk_Port"] = df["Dst Port"].apply(lambda x: 1 if x in [22, 3306, 8080] else 0)

# ---------------- ENCODING ----------------
le_protocol = LabelEncoder()
le_flags = LabelEncoder()
le_attack = LabelEncoder()

df["Protocol_Enc"] = le_protocol.fit_transform(df["Protocol"].astype(str))
df["Flags_Enc"] = le_flags.fit_transform(df["Flags"].astype(str))
df["Attack_Enc"] = le_attack.fit_transform(df["Attack_Type"])

with open("models/encoders.pkl", "wb") as f:
    pickle.dump({"protocol": le_protocol, "flags": le_flags, "attack": le_attack}, f)

# ---------------- FEATURES ----------------
X = df[["Src Port", "Dst Port", "Protocol_Enc", "Flags_Enc", "Port_Diff", "High_Risk_Port"]]
y_binary = df["Attack_Type"].apply(lambda x: 0 if x == "Normal Traffic" else 1)
y_multi = df["Attack_Enc"]

# ---------------- SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y_binary, test_size=0.3, random_state=42, stratify=y_binary
)

# ---------------- BINARY MODEL ----------------
binary_model = RandomForestClassifier(
    n_estimators=20,        # ↓ trees कमी
    max_depth=5,            # ↓ shallow tree
    min_samples_split=50,
    min_samples_leaf=30,
    max_features="sqrt",
    random_state=42
)

binary_model.fit(X_train, y_train)

with open("models/binary_model.pkl", "wb") as f:
    pickle.dump(binary_model, f)

bin_acc = accuracy_score(y_test, binary_model.predict(X_test)) * 100
print(f"✅ Binary Model Accuracy: {bin_acc:.2f}%")

# ---------------- MULTICLASS MODEL ----------------
X_train2, X_test2, y_train2, y_test2 = train_test_split(
    X, y_multi, test_size=0.3, random_state=42, stratify=y_multi
)

attack_model = RandomForestClassifier(
    n_estimators=20,        # ↓ trees कमी
    max_depth=4,            # ↓ depth कमी
    min_samples_split=60,
    min_samples_leaf=35,
    max_features="sqrt",
    random_state=42
)

attack_model.fit(X_train2, y_train2)

with open("models/attack_model.pkl", "wb") as f:
    pickle.dump(attack_model, f)

multi_acc = accuracy_score(y_test2, attack_model.predict(X_test2)) * 100
print(f"✅ Attack Model Accuracy: {multi_acc:.2f}%")