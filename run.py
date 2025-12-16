from app import app  # نستورد app مباشرة من init.py

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
