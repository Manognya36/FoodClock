# FoodClock

FoodClock is an OCR-based food expiry tracking web application developed using Flask, EasyOCR, and OpenCV.
Users can add food items either by uploading images for OCR-based extraction or through manual input. The project is built as an MVP with user authentication and database-backed expiry tracking.

## Features
- User authentication (login & signup)
- Add food items via image upload (OCR)
- Manual food item entry for better accuracy
- Expiry date tracking per user
- SQLite database integration

## Tech Stack
- Python
- Flask
- EasyOCR
- OpenCV
- SQLite
- HTML / CSS

## Limitations
- OCR accuracy depends on image quality
- Multiple date formats are not fully supported yet

## Future Improvements
- Keyword-based expiry detection (EXP, USE BY)
- Improved OCR accuracy using confidence scoring
- Expiry alerts and reminders
- UI/UX enhancements

## Note
This project was built as a Version 1 learning-focused MVP.
