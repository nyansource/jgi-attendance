# JGI Attendance Tracker

Auto-fetches your attendance from JGI Anveshana student portal and sends it to Discord.

Shows how many classes you need to attend to reach 75% in each subject.

## Requirements

- Python 3.8+
- Tesseract OCR

## Installation

### 1. Install Tesseract OCR

**Arch Linux:**
```bash
sudo pacman -S tesseract tesseract-data-eng
```

**Ubuntu/Debian:**
```bash
sudo apt install tesseract-ocr
```

**Windows:**
Download from https://github.com/UB-Mannheim/tesseract/wiki and add to PATH.

**macOS:**
```bash
brew install tesseract
```

### 2. Clone and install dependencies

```bash
git clone https://github.com/yourusername/jgi-attendance.git
cd jgi-attendance
pip install -r requirements.txt
```

### 3. Configure

Edit `config.yaml`:

```yaml
username: "your_enrollment_number"
password: "your_password"
webhook: "https://discord.com/api/webhooks/xxx/xxx"
```

- `username`: Your JGI enrollment number
- `password`: Your portal password
- `webhook`: Discord webhook URL (optional, leave empty to disable)

#### How to get Discord webhook URL:

1. Open Discord
2. Go to your server
3. Right click on a channel -> Edit Channel
4. Go to Integrations -> Webhooks
5. Click "New Webhook"
6. Copy webhook URL

## Usage

### Check attendance once (no Discord notification):

```bash
python check.py
```

### Run continuous monitoring (sends to Discord every 24h):

```bash
python main.py
```

## Output Example

```
[2025-01-17 16:30:00]
SUBJECT 1: 67.5% (27/40) [need 12 more]
SUBJECT 2: 61.3% (19/31) [need 17 more]
SUBJECT 3: 80.0% (8/10)
SUBJECT 4: 57.1% (20/35) [need 25 more]
```

The `[need X more]` shows how many consecutive classes you need to attend to reach 75%.

## Files

```
├── main.py          # Main script (24h loop + Discord)
├── check.py         # One-time check (no Discord)
├── config.yaml      # Your credentials
├── requirements.txt # Python dependencies
└── utils/
    ├── login.py     # Portal login + session
    ├── captcha.py   # CAPTCHA solver (OCR)
    ├── attendance.py# Attendance parser
    └── notify.py    # Discord webhook
```

## Troubleshooting

**"Max retries exceeded"**: CAPTCHA solver failed 3 times. Just run again.

**"Login failed"**: Check your username/password in config.yaml.

**Discord not sending**: Make sure webhook URL is correct and not empty.

## Note

This is for personal use. Don't spam the portal - the script has built-in delays.
