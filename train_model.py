import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pickle
import os
# 1. Dummy Data Create  (Training)
# Features: Website_Visits, Budget_Score, Emails_Opened
# Targets: 0 (Cold), 1 (Warm), 2 (Hot)
data = {
    'Website_Visits': [5, 10, 20, 40, 50, 60, 80, 90, 95, 100, 2, 45, 85],
    'Budget_Score':   [10, 20, 30, 40, 50, 60, 80, 90, 95, 100, 5, 55, 88],
    'Emails_Opened':  [0, 1, 1, 3, 4, 5, 8, 9, 10, 10, 0, 4, 9],
    'Lead_Class':     [0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 0, 1, 2] 
}

df = pd.DataFrame(data)

X = df[['Website_Visits', 'Budget_Score', 'Emails_Opened']]
y = df['Lead_Class']

# 2. Data Scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Model Training
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_scaled, y)

# 4. Model Save 
if not os.path.exists('models'):
    os.makedirs('models')

pickle.dump(model, open('models/lead_model.pkl', 'wb'))
pickle.dump(scaler, open('models/scaler.pkl', 'wb'))

print(" Model trained successfully! 'models/lead_model.pkl' created.")