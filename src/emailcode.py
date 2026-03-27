import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import boto3
from botocore.exceptions import ClientError
import json


def get_secret():

    secret_name = "emailfunc/gmail25pass"
    region_name = "us-east-2"

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        raise e

    secret = get_secret_value_response['SecretString']
    secret_dict = json.loads(secret)
    return secret_dict["gmail25pass"]
   


def findclasses():
    today = datetime.datetime.now().weekday()
    if  today== 1 or today == 3:
        return "You have 2 classes today"
    elif today == 0 or today== 2:
        return "you have 3 classes today "
    elif today == 4:
        return "you have 1 class today"
    else:
            return " WEEKEEND! NO CLASSES TODAY. BE FREE (still code tho)"
def lambda_handler(event, context):
    sender = "elizabethtulloch25@gmail.com"
    recipient = "elizabethtulloch11@gmail.com"
    password = get_secret()
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = recipient


    subject = "Good morning, Gorgeous"
    classmsg= findclasses()
    body = f"reminders : \n 1. your ocd does not define you \n 2. you are beautiful \n 3. you are capable \n 4. you are enough \nclasses:\n {classmsg}\n dont forget to go to the gym\n Have a great day"
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()                        # encrypts the connection
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())