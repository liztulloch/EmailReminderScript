import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os 

load_dotenv()
sender = os.getenv("FEMAIL")
recipient = os.getenv("TEMAIL")
password = os.getenv("PASS")

msg = MIMEMultipart()
msg["From"] = sender
msg["To"] = recipient
msg["Subject"] = "Hello!"
msg.attach(MIMEText("This is the email body.", "plain"))

with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()                        # encrypts the connection
    server.login(sender, password)
    server.sendmail(sender, recipient, msg.as_string())