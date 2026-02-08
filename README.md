# AI Sales Lead Scoring and Automation System

### Project Overview
This project is an AI-based Sales Lead Scoring system developed for HZ Software Solutions. It uses Machine Learning to classify business leads into three categories: Hot, Warm, and Cold. The system also includes an automated email follow-up feature that triggers specifically for high-priority leads.

### Features
* Machine Learning Classification: Categorizes leads based on website visits, budget score, and email engagement.
* Predictive Analytics: Calculates the conversion probability of each lead using a Random Forest model.
* Automated Follow-up: Integrates Gmail SMTP with App Passwords to send instant emails to Hot leads.
* Interactive Dashboard: A user-friendly Streamlit interface for real-time lead analysis.

### Tech Stack
* Language: Python
* Libraries: Pandas, Scikit-learn, Numpy, Streamlit, Smtplib
* Model: Random Forest Classifier
* Data Format: CSV

### File Structure
* app.py: The main Streamlit dashboard application.
* train_model.py: Script used to train the machine learning model.
* lead_processor.py: Contains the logic for processing inputs and making predictions.
* automation.py: Handles the SMTP email automation logic.
* leads.csv: The dataset used for training.
* models/: Folder containing saved .pkl files.

### How to Run
1. Install requirements: pip install pandas scikit-learn streamlit numpy
2. Train the model: python train_model.py
3. Launch the dashboard: streamlit run app.py