import os
import time
import re
from typing import Optional
import cv2
import pytesseract
from instagrapi import Client
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==========================================
# CONFIGURATION
# ==========================================
SESSION_ID = os.getenv("INSTAGRAM_SESSION_ID", "")
TARGET_ACCOUNT = os.getenv("TARGET_ACCOUNT", "")

# Regex: Matches 4 blocks of 4 digits, separated or not by spaces/hyphens
CODE_REGEX = r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b"

# Polling interval in seconds
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "15"))
# ==========================================

def clean_and_read_image(image_path: str) -> str:
    """
    Prepares an image and extracts text using Tesseract OCR.
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        str: Extracted text from the image
    """
    img = cv2.imread(image_path)
    if img is None:
        print(f"[-] Error reading image: {image_path}")
        return ""

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    
    extracted_text = pytesseract.image_to_string(thresh)
    return extracted_text

def extract_code(text: str) -> Optional[str]:
    """
    Extracts and validates the code from text, correcting common OCR errors.
    
    Args:
        text (str): Text extracted from OCR
        
    Returns:
        Optional[str]: Cleaned code if found, None otherwise
    """
    corrections = {
        'O': '0', 'o': '0', 'Q': '0',
        'I': '1', 'l': '1', 'i': '1',
        'S': '5', 's': '5',
        'B': '8'
    }
    
    corrected_text = text
    for incorrect_char, correct_char in corrections.items():
        corrected_text = corrected_text.replace(incorrect_char, correct_char)

    match = re.search(CODE_REGEX, corrected_text)
    
    if match:
        clean_code = re.sub(r"[-\s]", "", match.group(0))
        return clean_code
        
    return None

def main() -> None:
    """
    Main function that monitors Instagram stories and extracts codes using OCR.
    """
    # Validate configuration
    if not SESSION_ID or not TARGET_ACCOUNT:
        print("[-] Error: INSTAGRAM_SESSION_ID and TARGET_ACCOUNT environment variables are required.")
        print("[*] Please create a .env file with these variables. See .env.example for reference.")
        return
    
    print("[*] Starting Instagram Bot...")
    
    cl = Client()

    try:
        cl.login_by_sessionid(SESSION_ID)
        print("[+] Successfully logged in via SessionID.")
    except Exception as e:
        print(f"[-] Connection error: {e}")
        return

    try:
        target_user_id = cl.user_id_from_username(TARGET_ACCOUNT)
    except Exception as e:
        print(f"[-] Could not find account {TARGET_ACCOUNT}: {e}")
        return

    seen_stories = set()

    print(f"[*] Monitoring @{TARGET_ACCOUNT} stories.")

    while True:
        try:
            stories = cl.user_stories(target_user_id)
            
            for story in stories:
                if story.id not in seen_stories:
                    print(f"[*] New story detected (ID: {story.id})")
                    
                    if story.media_type == 1:  # 1 = image
                        print("[*] Downloading image...")
                        image_path = cl.story_download(story.pk, folder=".") 
                        
                        print("[*] Analyzing image with OCR...")
                        raw_text = clean_and_read_image(str(image_path))
                        
                        code = extract_code(raw_text)
                        
                        if code:
                            print(f"\n[!!!] SUCCESS: Code found: {code} [!!!]\n")
                            
                            # Copy to clipboard (macOS native)
                            os.system(f"printf '{code}' | pbcopy")
                            print("[+] Code copied to clipboard!")
                            
                            # Alert sounds (macOS native)
                            os.system("afplay /System/Library/Sounds/Glass.aiff &")
                            os.system("say 'Code detected' &")
                            
                        else:
                            print("[-] No code matching the format found in this story.")
                        
                        if os.path.exists(image_path):
                            os.remove(image_path)
                    else:
                        print("[-] Story is a video, skipping.")
                    
                    seen_stories.add(story.id)
            
            print(f"[*] Waiting {CHECK_INTERVAL} seconds before next check...")
            time.sleep(CHECK_INTERVAL)

        except Exception as e:
            print(f"[-] Error in monitoring loop: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
