"""Bülten HTML dosyasını Gmail SMTP ile gönderir.
Gerekli ortam değişkenleri: MAIL_USERNAME, MAIL_APP_PASSWORD; isteğe bağlı MAIL_TO (yoksa kendine).
Kullanım: python scripts/send_mail.py mail/test-bulten.html
"""
import os, re, sys, smtplib
from email.message import EmailMessage

path = sys.argv[1]
html = open(path, encoding="utf-8").read()
subject = re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip()
user = os.environ["MAIL_USERNAME"]
to = os.environ.get("MAIL_TO") or user

msg = EmailMessage()
msg["Subject"] = subject
msg["From"] = f"hilal update <{user}>"
msg["To"] = to
msg.set_content("Bugünün bülteni: https://hilalbayerr.github.io/hilal-update/")
msg.add_alternative(html, subtype="html")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
    s.login(user, os.environ["MAIL_APP_PASSWORD"])
    s.send_message(msg)
print("Gönderildi:", subject)
