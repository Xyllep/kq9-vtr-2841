#!/usr/bin/env python3
"""Отправка письма с VPN-ссылкой через SMTP (Mail.ru / Yandex / Gmail)."""
import smtplib, ssl, os, sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import urllib.request

SMTP_HOST = os.environ["SMTP_HOST"]        # напр. smtp.mail.ru:465 или smtp.yandex.ru:465
SMTP_USER = os.environ["SMTP_USER"]        # логин-почта отправителя
SMTP_PASS = os.environ["SMTP_PASS"]        # пароль приложения
TO = os.environ["MAIL_TO"]                 # почта жены
LINK = sys.argv[1]
QR_URL = sys.argv[2] if len(sys.argv) > 2 else None  # png qr на подмену (опц.)

msg = MIMEMultipart("alternative")
msg["Subject"] = "🔑 Свежая VPN-подписка (обнови в Happ)"
msg["From"] = SMTP_USER
msg["To"] = TO

html = f"""<div style="font-family:Arial,sans-serif;max-width:600px">
<p>Привет! Вот твоя свежая подписка (старая скоро закончится).</p>
<p style="font-size:18px;background:#f0f4ff;padding:14px;border-radius:10px;word-break:break-all">
<b>{LINK}</b></p>
<p><b>Как обновить в Happ:</b><br>
1. Открой Happ → Профиль/ключи → «+» → «Добавить подписку»<br>
2. Вставь ссылку выше → Готово ✅</p>
<p style="color:#888;font-size:12px">Письмо отправлено автоматически, отвечать не нужно.</p>
</div>"""
text = f"Новая VPN-подписка:\n{LINK}\n\nОбновить в Happ: Профиль -> + -> Добавить подписку -> вставить ссылку."

msg.attach(MIMEText(text, "plain", "utf-8"))
msg.attach(MIMEText(html, "html", "utf-8"))

host, port = SMTP_HOST.rsplit(":", 1)
ctx = ssl.create_default_context()
with smtplib.SMTP_SSL(host, int(port), context=ctx) as s:
    s.login(SMTP_USER, SMTP_PASS)
    s.send_message(msg)
print("[mail-sent]", TO)
