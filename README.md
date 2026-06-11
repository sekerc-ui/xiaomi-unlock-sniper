# Xiaomi Bootloader Unlock Sniper (Python)

A lightweight, cross-platform Python automation tool designed to help Xiaomi users secure their Bootloader Unlock requests by bypassing daily quota limits. It fires the unlock request exactly at 00:00:00 (UTC+8 Beijing Time) with millisecond precision.

This repository currently features the **Manual Token Method**. This approach ensures maximum compatibility, allowing the script to run seamlessly on almost any operating system (Linux, Windows, macOS) and even on Android devices (via Termux or Pydroid 3) without the need for heavy browser engines.

---

## 🚀 Features

* **Millisecond Precision:** Calculates the exact server reset time and waits in the background to fire the request at the perfect moment.
* **Auto-Translation:** Automatically detects your system language and adapts the terminal output (Currently supports English and Turkish).
* **Extremely Lightweight:** No heavy dependencies or browser automation tools (like Selenium or Playwright) are required. It runs entirely on basic HTTP requests.
* **Cross-Platform:** Works flawlessly on Linux (Arch/Ubuntu/etc.), Windows, macOS, and Android.

---

## 📥 Installation & Usage

### 1. Install Requirements
Make sure you have Python 3 installed on your system. Open your terminal or command prompt and install the required libraries:

```bash
pip install requests colorama ntplib pytz urllib3



2. Get Your Token (new_bbs_serviceToken)

Since this is the lightweight version, you need to grab your session token manually from your browser:

 1   Open your browser (Chrome/Edge on PC, or Kiwi Browser on Mobile).

 2   Open a new Incognito/Private window.

 3   Go to the official Xiaomi Global Community and log in to your Xiaomi account normally.

 4   Press F12 to open Developer Tools.

 5   Navigate to Application (or Storage) -> Cookies -> https://new.c.mi.com.

 6   Find the cookie named new_bbs_serviceToken and copy its long value.

3. Run the Bot

Open your terminal in the directory where the script is located and run:

python bot.py



Paste your copied token when prompted.

    Set your ping delay in milliseconds (e.g., 500 is a good starting point to compensate for server latency).

    Leave the terminal open! The bot will sleep in the background and automatically wake up to snipe the request at exactly 00:00:00 Beijing Time.

⚠️ Important Notes & Troubleshooting

    Tokens Expire: Do not run the bot 10 hours in advance! Xiaomi's session tokens expire relatively quickly. For the best results, get your token and run the bot 10-15 minutes before the daily quota reset (midnight in Beijing).

    Quota Full (Apply Result 3): Xiaomi servers are highly competitive. If you receive a "Quota Full" message, it means other users/bots were milliseconds faster than you. Adjust your delay (try 300, 400, or 600) and try again the next day.

    Account Blocked (Apply Result 4): Your account has a temporary restriction. The script will show you the exact date when the block will be lifted.
    
    
    
    Disclaimer
    
    
    This tool is created for educational purposes and as an alternative approach to existing sniping methods. It is not affiliated with, endorsed, or sponsored by Xiaomi Inc. Use this tool at your own risk. The developer is not responsible for any account bans or restrictions.
    
    
