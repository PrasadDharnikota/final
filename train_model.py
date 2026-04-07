import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

data = []

for _ in range(200):
    forms = np.random.randint(0, 10)
    scripts = np.random.randint(0, 20)
    missing_csp = np.random.randint(0, 2)

    if missing_csp == 1 and scripts < 5 and forms < 2:
        label = 'Misconfiguration'
    elif forms > 2 and scripts < 10:
        label = 'SQL Injection'
    elif scripts > 5 and missing_csp == 1:
        label = 'XSS'
    else:
        label = 'Misconfiguration'

    data.append([forms, scripts, missing_csp, label])

df = pd.DataFrame(data, columns=['forms','scripts','missing_csp','label'])
df.to_csv("vulnerability_data.csv", index=False)

# Train a simple model for the AI vulnerability scanner
X = df[['forms', 'scripts', 'missing_csp']]
y = df['label']

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Save the trained model to be loaded by vulnerability_detector.py
joblib.dump(model, 'vulnerability_model.pkl')

print("CSV and vulnerability_model.pkl created successfully!")