import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import dotenv


SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
USER = dotenv.get_key(dotenv.find_dotenv(), "EMAIL_USER")
PASSWORD = dotenv.get_key(dotenv.find_dotenv(), "EMAIL_PASSWORD")

TO="singun11@gmail.com"

msg = MIMEMultipart()
msg['From'] = USER
msg['To'] = TO
msg['Subject'] = "Test Email from Python"
msg.attach(MIMEText("This is a test email sent from a Python script.", 'plain'))

server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
server.set_debuglevel(1) # 상세 로그 확인
server.ehlo()
server.starttls()
server.ehlo()
server.login(USER, PASSWORD)
server.sendmail(USER, TO, msg.as_string())
server.quit()
