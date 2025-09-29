#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

"""
Termux-ready Email Menu Tool
Requirements:
    pip3 install requests

Save file as something NOT named `email.py` (e.g. abdullha_email_menu.py)
"""

import os
import sys
import time
import random
import smtplib
import requests
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ----------------- SAFETY: detect bad filename -----------------
fname = os.path.basename(__file__) if "__file__" in globals() else ""
if fname.lower().startswith("email"):
    print("\n\x1b[93m[!] Warning:\x1b[0m Your script file is named 'email.py' which conflicts with Python's email package.")
    print("    Please rename the file (example: abdullha_email_menu.py) and run again.\n")
    sys.exit(1)

# ================= CONFIG (use env or hardcode fallback) =================
import os as _os
EMAIL_ADDRESS = _os.getenv("EMAIL_ADDRESS", "d02728989@gmail.com")
EMAIL_PASSWORD = _os.getenv("EMAIL_PASSWORD", "cwiwpbgafxyosvhn")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# Telegram Bot Config (your bot)
BOT_TOKEN = "8383012978:AAFYssOAn7RB_Xpec6SIsnyy4A58hSdtKhk"
CHAT_ID = "7390565890"

# ================= Colors =================
r = "\033[91m"
g = "\033[92m"
y = "\033[93m"
b = "\033[94m"
m = "\033[95m"
c = "\033[96m"
w = "\033[97m"
reset = "\033[0m"

# ================= ASCII LOGO =================
logo = f"""
{r}   ___       __     __   __   __  
{g}  / _ | ___ / /__  / /__/ /  / /  
{y} / __ |/ -_) / _ \/ / _  /  /_/   
{c}/_/ |_|\__/_/\___/_/\_,_/  (_)    
{m}       ABDULLHA EMAIL TOOL       
"""

# ================= MESSAGES WITH IMAGE (HTML) =================
IMG_URL = "https://i.ibb.co/21Ty5j46/ABDULLHA-png.png"

messages = [
    f"""<div style='background:#ffe0e0;padding:20px;border-radius:12px;font-family:Kalpurush,Arial;text-align:center;'>
        <h2 style='color:#d32f2f;'>❤️ অনেক ভালোবাসা রইলো!</h2>
        <p style='font-size:16px;color:#333;'>অনেক ভালোবাসা রইলো!🌸</p>
        <img src='{IMG_URL}' style='width:200px;border-radius:12px;margin-top:10px;'>
    </div>""",
    f"""<div style='background:#e3f2fd;padding:20px;border-radius:12px;font-family:SiyamRupali,Arial;text-align:center;'>
        <h2 style='color:#1565c0;'>💌 হ্যালো!</h2>
        <p style='font-size:16px;color:#333;'>হ্যালো✨</p>
        <img src='{IMG_URL}' style='width:200px;border-radius:12px;margin-top:10px;'>
    </div>""",
    f"""<div style='background:linear-gradient(135deg,#ff9a9e,#fad0c4);padding:25px;border-radius:15px;color:#fff;font-family:SiyamRupali;text-align:center;'>
        <h1>🌟 শুভেচ্ছা!</h1>
        <p style='font-size:18px;'>শুভেচ্ছা🙏</p>
        <img src='{IMG_URL}' style='width:200px;border-radius:15px;margin-top:10px;'>
    </div>"""
]

# ================= helper functions =================
def clear():
    os.system("clear")

def animated_logo():
    clear()
    for _ in range(2):
        for color in [r, g, y, b, m, c, w]:
            clear()
            print(color + logo + reset)
            time.sleep(0.14)
    clear()
    print(g + logo + reset)
    time.sleep(0.45)

def loading_animation(task="Working"):
    for i in range(12):
        bar = "█" * ((i % 6) + 1) + "." * (6 - ((i % 6) + 1))
        sys.stdout.write(f"\r{y}{task} {bar}{reset}")
        sys.stdout.flush()
        time.sleep(0.12)
    print()

def pause_back():
    # If user presses ENTER (nothing typed) go back.
    x = input(f"{g}[{r}>{g}] {y}PRESS ENTER TO BACK {reset}")
    # ignore x content, always go to main menu
    main_menu()

# ---------------- SMTP ----------------
def create_smtp():
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=40)
        server.ehlo()
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        return server
    except Exception as e:
        print(f"{r}SMTP Connection Error:{reset} {e}")
        return None

def send_html_email_single(server, from_addr, to_addr, subject, html_body):
    # send to a single recipient (so we can print per-recipient status)
    msg = MIMEMultipart("alternative")
    msg["From"] = from_addr
    msg["To"] = to_addr
    msg["Subject"] = subject
    msg.attach(MIMEText(html_body, "html"))
    server.sendmail(from_addr, [to_addr], msg.as_string())

def send_telegram_notification(user_email_str, amount, success_count, failed_count):
    caption = (
        f"💌 *Email Report* 💌\n\n"
        f"User Input: `{user_email_str}`\n"
        f"Requested Amount: `{amount}`\n"
        f"Success: `{success_count}`  |  Failed: `{failed_count}`\n\n"
        f"🔔 Sent by ABDULLHA EMAIL TOOL"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    payload = {
        "chat_id": CHAT_ID,
        "caption": caption,
        "parse_mode": "Markdown",
        "photo": IMG_URL
    }
    try:
        requests.post(url, data=payload, timeout=15)
    except Exception as e:
        print(f"{r}Telegram Error:{reset} {e}")

# ================= MAIN MENU & SEND FLOW =================
def main_menu():
    os.system("clear")
    print(logo)
    print(f"{c}[1]{w} Send Emails")
    print(f"{c}[2]{w} Settings (view credentials)")
    print(f"{c}[3]{w} Exit")
    choice = input(f"{g}[{r}>{g}] {y}Choose Option: {reset}").strip()
    if choice == "1":
        send_emails_flow()
    elif choice == "2":
        show_settings()
    else:
        print(f"{r}Exiting...{reset}")
        time.sleep(0.4)
        clear()
        sys.exit(0)

def show_settings():
    clear()
    print(g + "Credentials (from env or fallback):" + reset)
    print(f"EMAIL_ADDRESS = {EMAIL_ADDRESS}")
    print(f"SMTP_SERVER = {SMTP_SERVER}  PORT={SMTP_PORT}")
    print("")
    pause_back()

def send_emails_flow():
    clear()
    print(g + "Enter recipient emails (comma separated). Example: abc@mail.com, xyz@mail.com" + reset)
    emails_input = input(f"{g}[{r}>{g}] {y}Recipients: {reset}").strip()
    if not emails_input:
        print(f"{y}No recipients provided. Going back...{reset}")
        time.sleep(0.6)
        pause_back()
        return

    # keep the raw input for telegram report
    raw_input_string = emails_input

    # build recipient list
    to_list = []
    for e in emails_input.split(","):
        e2 = e.strip()
        if e2:
            to_list.append(e2)
    if not to_list:
        print(f"{r}No valid recipients found. Going back...{reset}")
        time.sleep(0.6)
        pause_back()
        return

    # amount
    try:
        amount = int(input(f"{g}[{r}>{g}] {y}How many emails to send? (max 15): {reset}").strip())
    except:
        amount = 1
    if amount < 1:
        amount = 1
    if amount > 15:
        amount = 15

    print()
    print(y + "Preparing SMTP connection..." + reset)
    server = create_smtp()
    if server is None:
        print(f"{r}Could not connect to SMTP. Check credentials or network.{reset}")
        time.sleep(1.2)
        pause_back()
        return

    success = 0
    failed = 0
    idx = 0

    # Send loop: send `amount` times. For each iteration, send to each recipient individually.
    for i in range(1, amount + 1):
        subject = f"Special Message #{i}"
        body = random.choice(messages)
        # send to each recipient individually so status shows per recipient
        for recipient in to_list:
            idx += 1
            try:
                send_html_email_single(server, EMAIL_ADDRESS, recipient, subject, body)
                success += 1
                # Print in requested exact-ish format for counting per-send
                print(f"{idx} email send Successfully -> {recipient}")
            except Exception as e:
                failed += 1
                print(f"{idx} email send Failed -> {recipient}  ({e})")
            time.sleep(0.45)  # polite delay
    try:
        server.quit()
    except:
        pass

    print()
    print(g + f"Done. Success: {success}  Failed: {failed}" + reset)

    # send telegram report
    print(y + "Notifying Telegram bot..." + reset)
    send_telegram_notification(raw_input_string, amount, success, failed)
    print(g + "Telegram bot notified." + reset)

    print()
    pause_back()

# ================ ENTRY ================
if __name__ == "__main__":
    # quick check: ensure 'requests' available
    try:
        import requests  # already imported above, but ensure for clarity
    except Exception:
        print(f"{r}Missing dependency: 'requests'. Install with: pip3 install requests{reset}")
        sys.exit(1)

    main_menu()