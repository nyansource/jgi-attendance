import sys
sys.dont_write_bytecode = True
import re
from math import ceil
from bs4 import BeautifulSoup


def need_for_75(att, tot):
    need = ceil(3 * tot - 4 * att)
    return max(0, need)


def parse_attendance(html):
    soup = BeautifulSoup(html, "html.parser")
    names = {c: n.strip() for c, n in re.findall(r'<span>([A-Z0-9]+) - ([^<]+)</span>', html)}
    subjects = []
    i = 0
    while True:
        el = soup.find("input", {"id": f"ContentPlaceHolder1_rptAccordian_hfSubjectCode_{i}"})
        if not el:
            break
        code = el['value']
        perc = soup.find("span", {"id": f"ContentPlaceHolder1_rptAccordian_lblAttPercID_{i}"})
        tot = soup.find("span", {"id": f"ContentPlaceHolder1_rptAccordian_lblClsCondID_{i}"})
        att = soup.find("span", {"id": f"ContentPlaceHolder1_rptAccordian_lblClsAttID_{i}"})
        m = re.search(r"Total-(\d+)", att.text) if att else None
        t = int(tot.text) if tot else 0
        a = int(m.group(1)) if m else 0
        subjects.append({
            'name': names.get(code, code),
            'perc': float(perc.text.replace('%', '').strip()) if perc else 0,
            'att': a,
            'tot': t,
            'need': need_for_75(a, t),
        })
        i += 1
    return subjects


def format_attendance(subjects):
    lines = []
    for s in subjects:
        line = f"{s['name']}: {s['perc']:.1f}% ({s['att']}/{s['tot']})"
        if s['need'] > 0:
            line += f" [need {s['need']} more]"
        lines.append(line)
    return '\n'.join(lines)
