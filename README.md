# Xiaomi Bootloader Unlock Sniper (Python)

A powerful, cross-platform Python automation tool designed to help Xiaomi users secure their Bootloader Unlock requests by bypassing daily quota limits. It fires the unlock request exactly at 00:00:00 (UTC+8 Beijing Time) with millisecond precision.

This repository features **two different versions** depending on your needs and operating system:

---

## 🛠️ Choose Your Version

### 1. Auto Browser Version (`auto_browser_bot.py`)
* **Best for:** Windows, Linux, and macOS (Desktop users).
* **How it works:** It opens a real Chromium browser window automatically using `Playwright`. You just log in to your account normally (bypassing SMS/2FA or Captchas easily). The script automatically snatches your session token from the cookies, closes the browser, and waits for the countdown.

### 2. Manual Token Version (`manual_token_bot.py`)
* **Best for:** Android (Termux / Pydroid 3) or lightweight CLI usage.
* **How it works:** It does not require any heavy browser engine. You manually copy your `new_bbs_serviceToken` from your mobile browser (like Kiwi Browser) or PC browser, paste it into the terminal, and let it run.

---

## 📥 Installation & Setup

### 1. Install Requirements
Make sure you have Python 3 installed. Open your terminal or command prompt and install the core dependencies:

```bash
pip install requests colorama ntplib pytz urllib3 playwright




2. Additional Step for Auto Browser Version

If you choose to use the Auto Browser Version, you must install the lightweight browser engine by running:

python -m playwright install chromium


(If you are only going to use the Manual Token version, you can skip this browser installation).



🚀 How to Run
Running the Auto Browser Version:

python auto_browser_bot.py


 1 Wait for the browser window to open.

 2 Log in to your Xiaomi account.

 3 Once logged in, the browser will close automatically.

 4 Enter your ping delay in milliseconds (e.g., 500) when prompted in the terminal.
 
 
 
 
 Running the Manual Token Version:
 
 
python manual_token_bot.py


 1  Log in to the Xiaomi Global Community in your browser.

 2   Open Developer Tools (F12) -> Application -> Cookies and copy the value of new_bbs_serviceToken.

 3  Paste the token into the terminal when prompted.

 4   Enter your ping delay in milliseconds (e.g., 500).

 
 
⚠️ Important Notes

    Tokens Expire: Xiaomi session tokens do not last forever. Do not run the bot 10 hours in advance. For best results, run the scripts 10-15 minutes before the midnight reset in Beijing.

    Quota Full (Result 3): If you get a "Quota Full" message, it means other users or bots were milliseconds faster. Adjust your millisecond delay (try 300, 400, or 600) and try again the next day.
    
    
    Disclaimer
    
    
    This tool is for educational purposes only. It is not affiliated with or endorsed by Xiaomi Inc. Use at your own risk.
    
    
    
    
    
