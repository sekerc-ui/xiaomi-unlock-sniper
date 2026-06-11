import os
import sys
import time
import json
import hashlib
import random
import urllib3
import locale
from datetime import datetime, timezone, timedelta

# Gerekli paketlerin kontrolü
required_packages = ["requests", "ntplib", "pytz", "colorama", "playwright"]
for package in required_packages:
    try:
        __import__(package if package != "playwright" else "playwright.sync_api")
    except ImportError:
        os.system(f"{sys.executable} -m pip install {package}")

import requests
import ntplib
import pytz
from colorama import init, Fore
from playwright.sync_api import sync_playwright

init(autoreset=True)

CONFIG = {
    "version_code": "500411",
    "version_name": "5.4.11",
    "user_agent": "okhttp/4.12.0",
    "api_url": "https://sgp-api.buy.mi.com/bbs/api/global"
}

LANGS = {
    "tr": {
        "title": "=== Xiaomi Unlock Sniper Bot (Otomatik Tarayıcı Modu) ===",
        "browser_opening": "🌐 Tarayıcı açılıyor... Lütfen açılan pencereden giriş yapın.",
        "waiting_login": "⏳ Giriş yapmanız bekleniyor... Başarılı girişten sonra token otomatik alınacak.",
        "token_grabbed": "✅ Token başarıyla yakalandı! Tarayıcı kapatılıyor...",
        "ask_delay": "\nGecikme (ms) (örn 500): ",
        "checking": "Hesap durumu kontrol ediliyor...",
        "token_expired": "❌ HATA: Kullanılan Token'ın süresi dolmuş.",
        "can_apply": "[Hesap Durumu]: Başvuru yapılabilir.",
        "blocked_until": "[Hesap Durumu]: Engel var. Engelin kalkacağı tarih: ",
        "not_eligible": "[Hesap Durumu]: Başvuruya uygun değil veya zaten onaylanmış.",
        "wait_target": "Hedef zaman bekleniyor: ",
        "fired": "İstek fırlatıldı! Sonuç bekleniyor...",
        "success": "🎉 HARİKA HABER: Başvuru Onaylandı! Lütfen Mi Community uygulamasından durumu kontrol et.",
        "quota_full": "⚠️ KOTA DOLU: Rakipler senden birkaç salise daha hızlıydı. Bir Sonraki Deneme Zamanı: ",
        "req_rejected": "❌ REDDEDİLDİ: Sunucu isteği şüpheli buldu veya reddetti."
    },
    "en": {
        "title": "=== Xiaomi Unlock Sniper Bot (Auto Browser Mode) ===",
        "browser_opening": "🌐 Opening browser... Please log in from the new window.",
        "waiting_login": "⏳ Waiting for you to log in... Token will be grabbed automatically.",
        "token_grabbed": "✅ Token successfully grabbed! Closing browser...",
        "ask_delay": "\nDelay in ms (e.g., 500): ",
        "checking": "Checking account status...",
        "token_expired": "❌ ERROR: Token expired.",
        "can_apply": "[Account Status]: Eligible to apply.",
        "blocked_until": "[Account Status]: Blocked until: ",
        "not_eligible": "[Account Status]: Not eligible or already approved.",
        "wait_target": "Waiting for target time: ",
        "fired": "Request fired! Waiting for response...",
        "success": "🎉 GREAT NEWS: Application Approved! Please check the Mi Community app.",
        "quota_full": "⚠️ QUOTA FULL: Competitors were faster. Next attempt at: ",
        "req_rejected": "❌ REJECTED: Server rejected the request."
    }
}

def get_sys_lang():
    try:
        sys_lang, _ = locale.getdefaultlocale()
        if sys_lang and sys_lang.startswith('tr'):
            return "tr"
    except:
        pass
    return "en"

LANG = get_sys_lang()

def t(key):
    return LANGS[LANG].get(key, LANGS["en"].get(key, ""))

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def generate_device_id():
    return hashlib.sha1(f"{random.random()}-{time.time()}".encode('utf-8')).hexdigest().upper()

def get_token_with_playwright():
    print(f"{Fore.CYAN}{t('browser_opening')}{Fore.RESET}")
    with sync_playwright() as p:
        # Chromium tarayıcıyı görünür şekilde başlatıyoruz
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://new.c.mi.com/global/")
        print(f"{Fore.YELLOW}{t('waiting_login')}{Fore.RESET}")

        token = None
        while True:
            cookies = context.cookies()
            for cookie in cookies:
                if cookie['name'] == 'new_bbs_serviceToken':
                    token = cookie['value']
                    break
            if token:
                break
            time.sleep(1.5) # Çerezleri her 1.5 saniyede bir kontrol et

        print(f"{Fore.GREEN}{t('token_grabbed')}{Fore.RESET}")
        browser.close()
        return token

class XiaomiAPI:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": CONFIG["user_agent"]})
        self.http_pool = urllib3.PoolManager(maxsize=10, retries=True, timeout=15.0)

    def check_status(self, token, device_id):
        url = f"{CONFIG['api_url']}/user/bl-switch/state"
        headers = {"Cookie": f"new_bbs_serviceToken={token};versionCode={CONFIG['version_code']};versionName={CONFIG['version_name']};deviceId={device_id};"}

        try:
            print(f"{Fore.CYAN}{t('checking')}{Fore.RESET}")
            response = self.session.get(url, headers=headers)
            data = response.json()

            if data.get("code") == 100004:
                print(f"{Fore.RED}{t('token_expired')}{Fore.RESET}")
                return False

            state_data = data.get("data", {})
            is_pass = state_data.get("is_pass")
            btn_state = state_data.get("button_state")
            deadline = state_data.get("deadline_format", "")

            if is_pass == 4 and btn_state == 1:
                print(f"{Fore.GREEN}{t('can_apply')}{Fore.RESET}")
                return True
            elif is_pass == 4 and btn_state == 2:
                print(f"{Fore.YELLOW}{t('blocked_until')}{deadline}{Fore.RESET}")
                return True
            else:
                print(f"{Fore.RED}{t('not_eligible')}{Fore.RESET}")
                return False
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Fore.RESET}")
            return False

    def snipe_unlock(self, token, device_id, target_time):
        url = f"{CONFIG['api_url']}/apply/bl-auth"
        headers = {
            "Cookie": f"new_bbs_serviceToken={token};versionCode={CONFIG['version_code']};versionName={CONFIG['version_name']};deviceId={device_id};",
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": CONFIG["user_agent"]
        }
        body = json.dumps({"is_retry": True}).encode('utf-8')

        print(f"{Fore.YELLOW}{t('wait_target')}{target_time.strftime('%H:%M:%S.%f')}{Fore.RESET}")

        while True:
            now = datetime.now(timezone.utc).astimezone(pytz.timezone("Asia/Shanghai"))
            if (target_time - now).total_seconds() <= 0:
                break
            time.sleep(0.001)

        print(f"{Fore.GREEN}{t('fired')}{Fore.RESET}")
        try:
            res = self.http_pool.request('POST', url, headers=headers, body=body)
            data = json.loads(res.data.decode('utf-8'))
            code = data.get("code")
            res_data = data.get("data", {})

            if code == 0:
                apply_result = res_data.get("apply_result")
                deadline = res_data.get("deadline_format", "Unknown")

                if apply_result == 1:
                    print(f"\n{Fore.GREEN}{t('success')}{Fore.RESET}")
                elif apply_result == 3:
                    print(f"\n{Fore.YELLOW}{t('quota_full')}{deadline}{Fore.RESET}")
                elif apply_result == 4:
                    print(f"\n{Fore.RED}{t('blocked_until')}{deadline}{Fore.RESET}")
            elif code == 100004:
                print(f"\n{Fore.RED}{t('token_expired')}{Fore.RESET}")
            elif code == 100001:
                print(f"\n{Fore.RED}{t('req_rejected')}{Fore.RESET}")
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Fore.RESET}")

def get_beijing_time():
    client = ntplib.NTPClient()
    for server in ["ntp.aliyun.com", "time.asia.apple.com", "pool.ntp.org"]:
        try:
            response = client.request(server, version=3, timeout=3)
            return datetime.fromtimestamp(response.tx_time, timezone.utc).astimezone(pytz.timezone("Asia/Shanghai"))
        except:
            continue
    return datetime.now(timezone.utc).astimezone(pytz.timezone("Asia/Shanghai"))

def main():
    clear_screen()
    print(f"{Fore.MAGENTA}{t('title')}{Fore.RESET}\n")

    # Eskiden input aldığımız yeri Playwright fonksiyonu ile değiştirdik
    token = get_token_with_playwright()

    if not token:
        return

    api = XiaomiAPI()
    device_id = generate_device_id()

    if not api.check_status(token, device_id):
        return

    try:
        delay_ms = float(input(f"{Fore.YELLOW}{t('ask_delay')}{Fore.RESET}"))
    except:
        delay_ms = 500

    beijing_now = get_beijing_time()
    next_day = beijing_now + timedelta(days=1)
    target_time = next_day.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(milliseconds=delay_ms)

    api.snipe_unlock(token, device_id, target_time)

if __name__ == "__main__":
    main()
