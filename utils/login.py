import sys
sys.dont_write_bytecode = True
import time
from curl_cffi import requests
from bs4 import BeautifulSoup
from .captcha import solve_captcha


class StudentPortal:
    BASE = "https://student.jgianveshana.com"

    def __init__(self):
        self.session = requests.Session(impersonate="chrome")
        self.logged_in = False

    def _parse_state(self, html):
        soup = BeautifulSoup(html, "html.parser")
        return {
            'vs': soup.find("input", {"name": "__VIEWSTATE"})["value"],
            'vsg': soup.find("input", {"name": "__VIEWSTATEGENERATOR"})["value"],
            'ev': soup.find("input", {"name": "__EVENTVALIDATION"})["value"],
        }

    def _extract_png(self, data):
        end = data.find(b"IEND\xaeB`\x82")
        return data[:end + 8] if end != -1 else data

    def login(self, username, password, retries=3):
        for _ in range(retries):
            r = self.session.get(f"{self.BASE}/")
            state = self._parse_state(r.text)

            time.sleep(1)

            r = self.session.get(f"{self.BASE}/CaptchaImage.aspx")
            png = self._extract_png(r.content)
            captcha = solve_captcha(png)

            time.sleep(1)

            data = {
                '__LASTFOCUS': '',
                '__EVENTTARGET': '',
                '__EVENTARGUMENT': '',
                '__VIEWSTATE': state['vs'],
                '__VIEWSTATEGENERATOR': state['vsg'],
                '__EVENTVALIDATION': state['ev'],
                'txtUserName': username,
                'txtPassword': password,
                'txtCaptcha': captcha,
                'btnLogIn': 'Log In',
            }

            r = self.session.post(f"{self.BASE}/", data=data)

            if "Invalid Captcha" in r.text:
                continue

            if "lblValid" in r.text:
                soup = BeautifulSoup(r.text, "html.parser")
                lbl = soup.find("span", {"id": "lblValid"})
                if lbl and lbl.text.strip():
                    return False, lbl.text.strip('*')

            self.logged_in = True
            self.last_response = r
            return True, None

        return False, "Max retries exceeded"

    def get(self, path):
        return self.session.get(f"{self.BASE}{path}")

    def post(self, path, data):
        return self.session.post(f"{self.BASE}{path}", data=data)

    def get_profile(self):
        soup = BeautifulSoup(self.last_response.text, "html.parser")
        def lbl(id):
            el = soup.find("span", {"id": f"ContentPlaceHolder1_{id}"})
            return el.text.strip() if el else None
        return {
            'degree': lbl('lblDegree1'),
            'branch': lbl('lblBranchDesc'),
            'branch_code': lbl('lblBranchCode'),
            'semester': lbl('lblCSemester'),
        }

    def print_profile(self):
        p = self.get_profile()
        print(f"Degree: {p['degree']}")
        print(f"Branch: {p['branch']} ({p['branch_code']})")
        print(f"Semester: {p['semester']}")
