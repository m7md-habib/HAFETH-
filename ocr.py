def ocr_capture():
    import subprocess
    import cv2
    import pytesseract
    import re
    import datetime
    import os
    from flask import jsonify

    print("================ OCR DEBUG ================")

    image_path = "/home/mohammed/OCR_test/test.jpg"
    print("[INFO] Capturing image to:", image_path)

    subprocess.run([
        "rpicam-still",
        "--shutter", "50000",
        "--analoggain", "1",
        "--awb", "auto",
        "--denoise", "cdn_off",
        "--width", "3280",
        "--height", "2464",
        "-o", image_path
    ])

    if not os.path.exists(image_path):
        print("[ERROR] Image path does not exist!")
        return jsonify({"expiry_date": None})

    print("[INFO] Reading image from:", image_path)
    img = cv2.imread(image_path)

    scale_percent = 50
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    img_small = cv2.resize(img, (width, height))

    gray = cv2.cvtColor(img_small, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    dilated = cv2.dilate(thresh, kernel, iterations=1)

    custom_config = r'-c tessedit_char_whitelist=0123456789-/: --psm 6'
    text = pytesseract.image_to_string(dilated, config=custom_config)

    print("\n--- RAW OCR TEXT ---")
    print(text)

    # ??????? ??????? ??????? ????? YYYY-MM-DD
    date_pattern = r'\d{4}[-/]\d{1,2}[-/]\d{1,2}'
    dates = re.findall(date_pattern, text)
    if dates:
        try:
            dt = datetime.datetime.strptime(dates[0].replace("/", "-"), "%Y-%m-%d")
            formatted_date = dt.strftime("%Y-%m-%d")
            print("\n--- DETECTED DATE ---")
            print(formatted_date)
            return jsonify({"expiry_date": formatted_date})
        except ValueError:
            pass

    print("No date detected")
    return jsonify({"expiry_date": None})
