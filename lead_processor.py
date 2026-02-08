import pandas as pd
import pickle
import numpy as np
import os

class LeadScorer:
    def __init__(self):
        # Model loading with path check
        model_path = 'models/lead_model.pkl'
        scaler_path = 'models/scaler.pkl'
        
        if os.path.exists(model_path) and os.path.exists(scaler_path):
            self.model = pickle.load(open(model_path, 'rb'))
            self.scaler = pickle.load(open(scaler_path, 'rb'))
        else:
            raise FileNotFoundError("AI Model files missing! Please run 'python train_model.py' first.")

    def predict_lead(self, website_visits, budget, emails_opened):
        # Creating DataFrame to match training feature names
        features = pd.DataFrame([[website_visits, budget, emails_opened]], 
                                columns=['Website_Visits', 'Budget_Score', 'Emails_Opened'])
        
        # Applying scaling
        features_scaled = self.scaler.transform(features)
        
        # Prediction logic
        prediction = self.model.predict(features_scaled)[0]
        prob = self.model.predict_proba(features_scaled)[0][prediction] * 100
        
        # Mapping 0, 1, 2 to Labels
        categories = {2: "Hot", 1: "Warm", 0: "Cold"}
        
        return categories.get(prediction, "Cold"), round(prob, 2)