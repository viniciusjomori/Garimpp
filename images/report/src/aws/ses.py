import boto3
import os

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

from_name = os.getenv("EMAIL_FROM_NAME")
from_address = os.getenv("EMAIL_FROM_ADDRESS")

ses_client = boto3.client("ses")

def normalize_addresses(adresses) -> list[str]:
    if isinstance(adresses, []):
        return adresses

    if isinstance(adresses, str):
        return [adresses]

    if not adresses:
        return []

def send(content: str, subject=None, to=None, cc=None, bcc=None, files=None):
    to = normalize_addresses(to)
    cc = normalize_addresses(cc)
    bcc = normalize_addresses(bcc)
    files = files or []

    msg = create_message(content, subject, to, cc, files)

    ses_client.send_raw_email(
        Source=from_address,
        Destinations=to + cc + bcc,
        RawMessage={"Data": msg.as_string()}
    )
    
def create_message(content='', subject='', to=[], cc=[], files: list[tuple]=[]):
    msg = MIMEMultipart()
    msg['From'] = f'{from_name} <{from_address}>'
    msg['Subject'] = subject
    msg['To'] = ', '.join(to)
    msg['Cc'] = ', '.join(cc)

    msg.attach(MIMEText(content, 'html', 'utf-8'))
    attach_files(msg, files)
    
    return msg

def attach_files(msg: MIMEMultipart, files: list[tuple]=[]):
    for name, content in files:
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(content)
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename="{name}"')
        msg.attach(part)