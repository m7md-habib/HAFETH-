# notify.py
from datetime import datetime
import requests
from database.db import Product, SessionLocal

# إعدادات البوت
TOKEN = "------------"
CHAT_ID = --------

def send_telegram_message(text):
    """إرسال رسالة عبر Telegram"""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    try:
        response = requests.post(url, data=payload, timeout=5)
        return response.json()
    except Exception as e:
        print(f"خطأ عند إرسال رسالة Telegram: {e}")
        return None

def check_and_alert_products():
    """
    فحص جميع المنتجات:
    - إذا تبقى أقل من 7 أيام ولم يرسل التنبيه مسبقًا، يرسل رسالة.
    - يتم تمييز المنتج بأنه تم إرسال التنبيه لتجنب التكرار.
    """
    session = SessionLocal()
    today = datetime.today().date()
    products = session.query(Product).all()

    for p in products:
        if not p.expiry_date:
            continue

        # نتحقق من الحقل alert_sent (أضف هذا الحقل في قاعدة البيانات)
        if getattr(p, "alert_sent", False):
            continue

        days_left = (p.expiry_date - today).days

        if days_left <= 7:
            if days_left > 3:
                msg = f"تنبيه: المنتج '{p.name}' باقي له {days_left} أيام على انتهاء الصلاحية."
            elif days_left > 0:
                msg = f"تنبيه عاجل: المنتج '{p.name}' باقي له {days_left} أيام فقط!"
            else:
                msg = f"انتهت صلاحية المنتج '{p.name}'! لا تستخدمه."

            # إرسال الرسالة
            send_telegram_message(msg)

            # تحديث المنتج بأنه تم إرسال التنبيه
            p.alert_sent = True
            session.commit()

    session.close()
