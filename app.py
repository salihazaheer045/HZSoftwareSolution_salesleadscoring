import streamlit as st
from lead_processor import LeadScorer
from automation import send_follow_up

# Page Setup
st.set_page_config(page_title="AI Lead Scoring Dashboard", page_icon="📈")
st.title("AI Sales Lead Scoring & Automation")

# Input Form
with st.form("lead_form"):
    st.subheader("Enter Lead Details")
    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    
    # Sliders for data collection
    col1, col2 = st.columns(2)
    with col1:
        activity = st.slider("Website Visits", 0, 100, 50)
    with col2:
        budget = st.slider("Budget Score", 0, 100, 50)
        
    emails_opened = st.number_input("Emails Opened", 0, 20, 5)
    
    submit = st.form_submit_button("Analyze & Automate")

if submit:
    if name and email:
        try:
            # 1. AI Prediction Call
            scorer = LeadScorer()
            status, prob = scorer.predict_lead(activity, budget, emails_opened)
            
            st.write("---")
            st.subheader(f"Lead Status: {status}")
            
            # 2. Probability & Visualization
            col_metric1, col_metric2 = st.columns(2)
            col_metric1.metric(label="Conversion Probability", value=f"{prob}%")
            col_metric2.metric(label="Lead Category", value=status)
            
            # Progress Bar logic
            if status == "Hot":
                st.progress(100)
                st.balloons()
            elif status == "Warm":
                st.progress(50)
            else:
                st.progress(20)
            
            # 3. Automation Trigger
            with st.spinner('Processing Automation...'):
                auto_msg = send_follow_up(email, name, status)
            
            if "failed" in auto_msg:
                st.error(auto_msg)
            else:
                st.success(auto_msg)
            
        except FileNotFoundError as e:
            st.error(f"Error: {e}")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
    else:
        st.warning("⚠️ Please provide both Name and Email to proceed.")