import smtplib
from email.message import EmailMessage

def send_follow_up(lead_email, lead_name, status):
    """Hot leads ko automatically real email bhejta hai"""
    
    if status == "Hot":
        # Email Content
        msg = EmailMessage()
        msg.set_content(f"Hi {lead_name},\n\nWe noticed your great interest in our services. Our team is ready to help you grow. Let's schedule a quick call!")
        msg['Subject'] = 'Priority Follow-up from HZ Software Solutions'
        msg['From'] = "hirasaliha404@gmail.com" 
        msg['To'] = lead_email

        try:
            # GMAIL SMTP CONFIGURATION
            server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
            #  IMP:  Gmail  App Password
            server.login("hirasaliha404@gmail.com", "cgru cngl ywbh ixch") 
            server.send_message(msg)
            server.quit()
            
            print(f"Real Email sent to: {lead_email}")
            return f" Hot Lead! Automated Email sent to {lead_name}."
        except Exception as e:
            print(f" Error: {e}")
            return "Automation triggered, but email delivery failed (Check SMTP/Password)."
    
    elif status == "Warm":
        return " Lead added to Nurturing List (No email sent yet)."
    
    return " Cold lead logged for future analysis."