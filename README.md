HAFETH+

HAFETH+ is a smart refrigerator management prototype designed to reduce food waste by helping users track expiration dates and make better use of the food they already have.

The system combines computer vision, OCR, and a web-based interface to monitor stored products, detect expiration dates, and suggest recipes based on available ingredients — prioritizing items that will expire soon.

This project was developed as an academic prototype and was presented at Engineering Design Day.

⸻

Problem Statement

Food is often forgotten inside refrigerators, leading to spoilage, unnecessary waste, and financial loss.
Most households rely on memory or manual checks, which is inefficient and unreliable.

⸻

Solution

HAFETH+ provides an automated way to:
	•	Capture product images using a camera
	•	Extract expiration dates using OCR
	•	Store products in a database
	•	Suggest recipes based on available items
	•	Prioritize recipes using ingredients that are closest to expiration

All of this is managed through a simple web interface.

⸻

Key Features
	•	OCR-based Expiry Date Detection
Automatically reads expiration dates from product packaging.
	•	Web Interface (Flask)
Add, view, and manage products through a browser.
	•	Smart Recipe Suggestions
Recipes are suggested based on stored products and sorted by expiration priority.
	•	Database Integration
All products and dates are stored and managed persistently.
	•	Hardware Integration
Uses a Raspberry Pi and camera module.
  • Telegram Bot Notifications (Temporary Solution)*  
  A Telegram bot is integrated to send reminders and alerts about products that are close to their expiration date.  
  This was implemented as a temporary and practical notification solution during the prototype phase.

⸻

Hardware Components
	•	Raspberry Pi 5
	•	Camera Module 2
	•	3D Printed Case from MakerWorld for the Raspberry Pi and camera.

⸻

Software & Technologies
	•	Programming Language: Python
	•	Web Framework: Flask
	•	Computer Vision: OpenCV
	•	OCR Engine: Tesseract OCR
	•	Database: SQLite
  •	Telegram Bot API
	•	Frontend: HTML, CSS, JavaScript

All source code files are attached separately, each named according to its function.

⸻

Database & Recipe Logic
	•	Products are stored with:
	•	Name
	•	Expiry date
	•	Recipes are matched against available products.
	•	Recipes are prioritized based on the earliest expiration date of their required ingredients to minimize food waste.

⸻

Project Structure 
HAFETH+/
│
├── app/                     
│   ├── __init__.py          # Flask app initialization, routes
│   ├── templates/           
│   │   ├── index.html
│   │   ├── add.html
│   │   ├── products.html
│   │   ├── recipes.html
│   │   └── fridge.html
│   └── static/              
│       └── style.css
│       
│
├── database/                
│   ├── db.py                # SQLAlchemy models & session
│   └── r_db.py              # Recipes database / mock data
│
├── services/                
│   └── ocr.py               # OCR capture & read
│
├── notify.py                # Telegram bot notifications
└── run.py                   # Entry point to run Flask app


⸻

Screenshots

Screenshots of the web interface and system workflow will be added here:
	•	Home Page
  ![WhatsApp Image 2025-12-16 at 7 27 21 PM (2)](https://github.com/user-attachments/assets/5ab05116-9371-4427-9b8f-df79dd48a806)
	•	Add Product Page
  ![WhatsApp Image 2025-12-16 at 7 27 21 PM (3)](https://github.com/user-attachments/assets/6174949d-4279-4672-a737-a694f5c1ca99)
	•	Products List
  ![WhatsApp Image 2025-12-16 at 7 27 21 PM (1)](https://github.com/user-attachments/assets/ab16b994-e6a1-4d4a-b5dc-f04e8d847367)
	•	Recipe Suggestions Page
  ![WhatsApp Image 2025-12-16 at 7 27 21 PM](https://github.com/user-attachments/assets/3de3047b-5154-4d6e-a99c-2adc6515c507)
  •	Telegram Page
  ![WhatsApp Image 2025-12-16 at 7 45 14 PM](https://github.com/user-attachments/assets/e893a1ae-6f16-40e3-87fc-61c8f11c299c)


⸻

Academic Context
	•	Developer: Mohammed Habibullah
	•	University: King Abdulaziz University
	•	College: Faculty of Engineering
	•	Department: Civil Engineering
	•	Project Type: Academic Prototype
	•	Exhibited At: Engineering Design Day

⸻
 Future Improvements

- Develop a dedicated mobile or web-based notification system instead of relying on Telegram bots
- Improve OCR accuracy by training a custom model specifically for food expiration labels
- Support multiple date formats and different languages on product packaging
- Add user accounts to support multiple users and multiple fridges
- Enable cloud database synchronization instead of local storage
- Improve the web interface design and user experience
- Add analytics to track food waste reduction over time
- Integrate barcode scanning to automatically identify products

This project is a prototype.
It is functional but intended for demonstration, experimentation, and future improvement.

⸻
Notes

*All codes and models are attached.*

This repository is shared for educational and portfolio purposes.
The idea and implementation may evolve as the project continues to develop.

⸻

Final.
