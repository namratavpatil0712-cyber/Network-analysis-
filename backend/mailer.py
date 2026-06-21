# mailer.py

from config import MAIL_ENABLED

def send_alert_email(to, subject, message):
    if not MAIL_ENABLED:
        print("Mail service disabled (Demo Mode)")
        return False

    # Real mail logic intentionally disabled
    return True
