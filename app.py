from flask import Flask, render_template, request, jsonify, session, redirect
from database import init_db, add_item, get_all_items, add_user, authenticate_user, delete_item, update_item
import easyocr, cv2, numpy as np, re

app = Flask(__name__)
app.secret_key = "foodclock_secret"
init_db()

reader = easyocr.Reader(['en'], gpu=False)

def extract_expiry(image_file):
    img_bytes = np.frombuffer(image_file.read(), np.uint8)
    img = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    results = reader.readtext(gray)
    text = " ".join([r[1] for r in results])
    match = re.search(r'(\d{2}[/-]\d{2}[/-]\d{2,4})', text)
    return match.group(1) if match else None, text

@app.route('/')
def home(): return render_template('index.html')

@app.route('/login')
def login(): return render_template('login.html')

@app.route('/signup')
def signup(): return render_template('signup.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session: return redirect('/login')
    return render_template('dashboard.html')

@app.route('/add_item')
def add_item_page(): return render_template('add_item.html')

@app.route('/manual_add')
def manual_add_page(): return render_template('manual_add.html')

@app.route('/scan_add')
def scan_add_page(): return render_template('scan_item.html')

@app.route('/track_items')
def track_items_page(): return render_template('track_item.html')

@app.route('/api/signup', methods=['POST'])
def api_signup():
    d = request.json
    add_user(d['full_name'], d['username'], d['email'], d['password'])
    return jsonify({"success": True})

@app.route('/api/login', methods=['POST'])
def api_login():
    d = request.json
    user = authenticate_user(d['username'], d['password'])
    if not user: return jsonify({"error": "Invalid credentials"}), 401
    session['user_id'] = user[0]
    return jsonify({"success": True})

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/api/add_item', methods=['POST'])
def api_add_item():
    if 'user_id' not in session:
        return jsonify({"error": "Not logged in"}), 401
    try:
        d = request.json
        add_item(session['user_id'], d['item_name'], d['expiry_date'], int(d['quantity']))
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/items')
def items():
    return jsonify(get_all_items(session['user_id']))

@app.route('/scan_item', methods=['POST'])
def scan_item():
    image = request.files['image']
    expiry, text = extract_expiry(image)
    name = text.split()[0] if text else "Scanned Item"
    add_item(session['user_id'], name, expiry, 1)
    return jsonify({"item_name": name, "expiry_date": expiry})

@app.route('/api/delete_item', methods=['POST'])
def api_delete_item():
    if 'user_id' not in session:
        return jsonify({"error": "Not logged in"}), 401
    try:
        d = request.json
        delete_item(session['user_id'], int(d['item_id']))
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/edit')
def edit_item_page():
    if 'user_id' not in session:
        return redirect('/login')
    items = get_all_items(session['user_id'])
    return render_template('edit.html', items=items)

@app.route('/api/update_item', methods=['POST'])
def api_update_item():
    if 'user_id' not in session:
        return jsonify({"error": "Not logged in"}), 401
    try:
        d = request.json
        update_item(session['user_id'], d['item_id'], d['item_name'], d['expiry_date'], int(d['quantity']))
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
