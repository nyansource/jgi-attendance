import sys
sys.dont_write_bytecode = True
import time
from datetime import datetime
import yaml
from utils.login import StudentPortal
from utils.attendance import parse_attendance, format_attendance
from utils.notify import send_discord


def fetch():
    with open("config.yaml") as f:
        cfg = yaml.safe_load(f)

    portal = StudentPortal()
    ok, err = portal.login(cfg['username'], cfg['password'])
    if not ok:
        raise Exception(err)

    profile = portal.get_profile()
    r = portal.get("/ui/Academics/js_Class_Attendance_for_a_Week.aspx")
    subjects = parse_attendance(r.text)
    return cfg, profile, subjects


def check():
    login_fails = 0
    while True:
        try:
            _, _, subjects = fetch()
            print(f"\n[{datetime.now()}]")
            print(format_attendance(subjects))
            return subjects
        except Exception as e:
            err = str(e)
            if "Invalid" in err or "password" in err.lower():
                login_fails += 1
                if login_fails >= 3:
                    print(f"[{datetime.now()}] Login failed 3 times: {e}")
                    return None
            print(f"[{datetime.now()}] Error: {e}, retrying...")
            time.sleep(2)


def notify():
    login_fails = 0
    while True:
        try:
            cfg, profile, subjects = fetch()
            print(f"\n[{datetime.now()}]")
            print(format_attendance(subjects))
            if cfg.get('webhook'):
                if send_discord(cfg['webhook'], profile, subjects):
                    print("Sent to Discord")
                    return True
                else:
                    raise Exception("Discord send failed")
            return True
        except Exception as e:
            err = str(e)
            if "Invalid" in err or "password" in err.lower():
                login_fails += 1
                if login_fails >= 3:
                    print(f"[{datetime.now()}] Login failed 3 times: {e}")
                    return False
            print(f"[{datetime.now()}] Error: {e}, retrying...")
            time.sleep(5)


def main():
    while True:
        notify()
        time.sleep(86400)


if __name__ == "__main__":
    main()
