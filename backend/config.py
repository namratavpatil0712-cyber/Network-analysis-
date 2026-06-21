import os

APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "cyber_project_secret")

# MAIL CONFIG (DEMO MODE - OFF)
MAIL_ENABLED = False
MAIL_SENDER = "noreply@cyberdemo.com"
MAIL_PASSWORD = "demo_password"
MAIL_SMTP = "smtp.gmail.com"
MAIL_PORT = 587
