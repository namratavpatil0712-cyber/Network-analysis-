import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.metrics import confusion_matrix
import os

# ✅ Create folder if not exists
os.makedirs("static/graphs", exist_ok=True)

# Data
classes = ['Normal', 'DDoS', 'Brute Force', 'XSS', 'SQL Injection']

precision = [0.95, 0.96, 0.87, 0.85, 0.69]
recall =    [0.93, 0.95, 0.88, 0.88, 0.65]
f1_score =  [0.94, 0.95, 0.87, 0.86, 0.67]
fpr =       [0.06, 0.04, 0.05, 0.03, 0.02]

# ---------------- GRAPH 1: Precision/Recall/F1 ----------------
x = np.arange(len(classes))
width = 0.25

plt.figure()
plt.bar(x - width, precision, width, label='Precision')
plt.bar(x, recall, width, label='Recall')
plt.bar(x + width, f1_score, width, label='F1-Score')

plt.xlabel('Attack Classes')
plt.ylabel('Score')
plt.title('Performance Comparison of Attack Classes')
plt.xticks(x, classes, rotation=20)
plt.legend()
plt.tight_layout()

plt.savefig("static/graphs/graph1_performance.png")
plt.close()

# ---------------- GRAPH 2: FPR ----------------
plt.figure()
plt.bar(classes, fpr)

plt.xlabel('Attack Classes')
plt.ylabel('False Positive Rate')
plt.title('False Positive Rate Comparison')
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("static/graphs/graph2_fpr.png")
plt.close()

# ---------------- GRAPH 3: Accuracy ----------------
models = ['Binary-CICIDS', 'Multi-CICIDS', 'Binary-Synthetic', 'Multi-Synthetic']
accuracy = [94.3, 92.8, 85.0, 83.0]

plt.figure()
plt.bar(models, accuracy)

plt.xlabel('Model Type')
plt.ylabel('Accuracy (%)')
plt.title('Overall Model Accuracy Comparison')
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("static/graphs/graph3_accuracy.png")
plt.close()

# ---------------- GRAPH 4: Line Graph ----------------
plt.figure()
plt.plot(classes, precision, marker='o', label='Precision')
plt.plot(classes, recall, marker='o', label='Recall')

plt.xlabel('Attack Classes')
plt.ylabel('Score')
plt.title('Precision vs Recall Comparison')
plt.legend()
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("static/graphs/graph4_line.png")
plt.close()

# ---------------- GRAPH 5: Confusion Matrix ----------------
y_true = [0,1,2,3,4,0,1,2,3,4]
y_pred = [0,1,2,3,3,0,1,2,4,4]

cm = confusion_matrix(y_true, y_pred)

plt.figure()
sns.heatmap(cm, annot=True, fmt='d',
            xticklabels=classes,
            yticklabels=classes)

plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.tight_layout()

plt.savefig("static/graphs/graph5_confusion.png")
plt.close()

print("✅ All graphs generated successfully in static/graphs folder!")