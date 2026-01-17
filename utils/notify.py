import sys
sys.dont_write_bytecode = True
from curl_cffi import requests


def send_discord(webhook_url, profile, subjects):
    lines = []
    for s in subjects:
        line = f"**{s['name']}**: {s['perc']:.1f}% ({s['att']}/{s['tot']})"
        if s['need'] > 0:
            line += f" `[need {s['need']}]`"
        lines.append(line)
    embed = {
        "title": f"{profile['degree']} - {profile['branch']} (Sem {profile['semester']})",
        "description": "\n".join(lines),
        "color": 0x5865F2
    }
    r = requests.post(webhook_url, json={"embeds": [embed]})
    return r.status_code == 204
