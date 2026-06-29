# OCR Extract Instagram Bot

An automated Instagram bot that monitors target account stories and automatically extracts codes using OCR (Optical Character Recognition). When a code is detected, it's copied to the clipboard and an alert is triggered.

## Features

- 🤖 **Automated Story Monitoring**: Continuously monitors a target Instagram account for new stories
- 🔍 **OCR Code Extraction**: Uses Tesseract OCR to extract codes from story images
- 🧠 **Smart Error Correction**: Automatically corrects common OCR misreadings (O→0, I→1, S→5, B→8)
- 📋 **Auto-Clipboard**: Extracted codes are automatically copied to clipboard
- 🔔 **Audio Alerts**: Plays sound notifications and text-to-speech alerts when codes are detected
- ⚙️ **Configurable**: Easy configuration via environment variables
- 🖼️ **Image Processing**: Enhanced image processing for better OCR accuracy

## Requirements

- Python 3.8+
- Tesseract OCR engine installed on your system
- Instagram account with valid session credentials

### System Dependencies

**macOS:**

```bash
brew install tesseract
```

**Ubuntu/Debian:**

```bash
sudo apt-get install tesseract-ocr
```

**Windows:**
Download and install from [GitHub tesseract releases](https://github.com/UB-Mannheim/tesseract/wiki)

## Installation

1. **Clone the repository:**

```bash
git clone https://github.com/yourusername/ocr-extract-insta.git
cd ocr-extract-insta
```

2. **Create a virtual environment (recommended):**

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Python dependencies:**

```bash
pip install -r requirements.txt
```

4. **Setup environment variables:**

```bash
cp .env.example .env
```

## Configuration

### Getting Your Instagram Session ID

1. Open Instagram in your web browser (instagram.com)
2. Log in with your account
3. Open **Developer Tools** (F12 or Right-click → Inspect)
4. Go to the **Application** tab
5. Look for **Cookies** → **instagram.com**
6. Find the **sessionid** cookie and copy its value

### Setup `.env` file

Edit the `.env` file and add your credentials:

```
INSTAGRAM_SESSION_ID=your_session_id_here
TARGET_ACCOUNT=username_to_monitor
CHECK_INTERVAL=15
```

**Variables:**

- `INSTAGRAM_SESSION_ID`: Your Instagram session ID (from steps above)
- `TARGET_ACCOUNT`: The Instagram username to monitor (without @)
- `CHECK_INTERVAL`: How often to check for new stories in seconds (default: 15)

## Usage

Run the bot:

```bash
python ocr_extract.py
```

The bot will:

1. Connect to Instagram using your session ID
2. Start monitoring the target account's stories
3. Download and analyze each new story image
4. Extract codes and copy them to clipboard
5. Display alerts when codes are found

## How It Works

### Code Format

The bot searches for codes matching this pattern:

- 4 blocks of 4 digits
- Separated by spaces or hyphens (optional)
- Examples: `1234-5678-9012-3456` or `1234 5678 9012 3456` or `1234567890123456`

### OCR Error Correction

The bot automatically corrects common OCR mistakes:

- O, o, Q → 0 (zero)
- I, l, i → 1 (one)
- S, s → 5 (five)
- B → 8 (eight)

### Image Processing

Images are:

1. Converted to grayscale for better text detection
2. Enhanced with binary threshold for contrast
3. Processed by Tesseract OCR
4. Cleaned and validated against the code regex

## Output Examples

### Code Found

```
[*] New story detected (ID: 3054678901234567890)
[*] Downloading image...
[*] Analyzing image with OCR...

[!!!] SUCCESS: Code found: 1234567890123456 [!!!]

[+] Code copied to clipboard!
```

### No Code Found

```
[*] New story detected (ID: 3054678901234567890)
[*] Downloading image...
[*] Analyzing image with OCR...
[-] No code matching the format found in this story.
```

## Project Structure

```
ocr-extract-insta/
├── ocr_extract.py          # Main bot script
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Security Considerations

⚠️ **Important:**

- Never commit your `.env` file to version control
- Keep your session ID secure and private
- Session IDs can expire; you may need to refresh them periodically
- Instagram terms of service may restrict bot usage

## Troubleshooting

### Bot can't connect to Instagram

- Check if your session ID has expired (sessions expire after ~90 days)
- Verify your session ID is correct in the `.env` file
- Check your internet connection

### OCR not extracting text properly

- Ensure Tesseract is installed: `tesseract --version`
- Try improving image quality/lighting in stories
- Adjust the binary threshold value in `clean_and_read_image()` function

### Audio alerts not working

- Verify on macOS: `/System/Library/Sounds/Glass.aiff` exists
- On other systems, modify the audio command to use your system's sound player

## License

This project is provided for educational purposes. Use at your own risk.

## Disclaimer

This bot is for personal use and educational purposes. Ensure compliance with:

- Instagram's Terms of Service
- Local laws and regulations
- Account security best practices

Unauthorized automation on Instagram may violate their terms and result in account restrictions.

## Contributing

Feel free to submit issues and enhancement requests!

## Author

Created as a portfolio project for automated Instagram story monitoring and OCR code extraction.
