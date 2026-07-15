# FoodClock

Snap a photo of a food package or enter it manually — FoodClock tracks expiry dates so nothing goes to waste.

FoodClock is an OCR-based food expiry tracking web application built with Flask, EasyOCR, and OpenCV. Users can add food items either by uploading images for OCR-based extraction or through manual input. The project is built as an MVP with user authentication and database-backed expiry tracking.

## Features
- User authentication (login & signup)
- Add food items via image upload (OCR)
- Manual food item entry for better accuracy
- Edit and delete tracked items
- Expiry date tracking per user
- SQLite database integration

## Tech Stack
- Python / Flask
- EasyOCR + OpenCV (image processing & text extraction)
- SQLite (via `sqlite3`)
- HTML / CSS (Jinja2 templates)

## Project Structure
```
FoodClock/
├── app.py              # Flask routes, OCR extraction logic
├── database.py         # SQLite schema, user & item queries
├── items.db             # SQLite database (auto-created)
├── static/
│   └── images/
└── templates/
    ├── index.html
    ├── login.html
    ├── signup.html
    ├── dashboard.html
    ├── add_item.html
    ├── manual_add.html
    ├── scan_item.html
    ├── track_item.html
    └── edit.html
```

## Installation

1. Clone the repo
   ```bash
   git clone https://github.com/<your-username>/FoodClock.git
   cd FoodClock
   ```

2. Install dependencies
   ```bash
   pip install flask easyocr opencv-python numpy
   ```
   > EasyOCR downloads its recognition model the first time it runs, so the first startup will take longer and needs an internet connection.

3. Run the app
   ```bash
   python app.py
   ```

4. Visit `http://127.0.0.1:5000` in your browser

The SQLite database (`items.db`) and its tables are created automatically on first run — no manual setup needed.

## How It Works
1. Sign up / log in.
2. Add an item by either:
   - **Scanning**: upload a photo of the package. EasyOCR reads the text, OpenCV preprocesses the image, and a regex extracts a date pattern (`DD/MM/YY` or `DD-MM-YYYY`).
   - **Manual entry**: type in the item name, expiry date, and quantity directly.
3. View, edit, or delete tracked items from the dashboard.

## Limitations
- OCR accuracy depends on image quality and lighting
- Only one date format pattern is currently matched — labels with different formats (e.g. `MON YYYY`, "EXP" prefixes) may not be detected
- Scanned item names default to the first word of the extracted text, which isn't always the product name
- No expiry reminders/notifications yet

## Future Improvements
- Keyword-based expiry detection (`EXP`, `USE BY`, `BEST BEFORE`)
- Support for multiple date formats
- Improved OCR accuracy using confidence scoring
- Expiry alerts and reminders
- UI/UX enhancements

## License
MIT
