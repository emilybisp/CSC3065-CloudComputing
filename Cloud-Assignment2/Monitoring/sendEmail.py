import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def sendEmail(subject, body, logfilepath):
    recipient_email = "emilybisp@gmail.com"
    sender_email = "eb40328219@gmail.com"
    sender_password = "ohsm uudd kypf zcpi"

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    email_body = body+'\n\nLog file path: '+logfilepath
    message.attach(MIMEText(email_body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())
            print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")
