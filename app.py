"""
Rasoi Treats by Archita Shah - Flask Web Application
Tech Stack: Python, Flask, SQLite, HTML, CSS, JavaScript
"""

from flask import Flask, render_template, request, jsonify
import sqlite3
import os
from datetime import datetime

# ─────────────────────────────────────────────

# App Configuration
# ─────────────────────────────────────────────
app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), "rasoi_treats.db")

# ─────────────────────────────────────────────
# Database Setup
# ─────────────────────────────────────────────
def get_db():
    """Connect to SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Create tables and seed menu data if not exists."""
    conn = get_db()
    c = conn.cursor()

    # Menu items table
    c.execute("""
        CREATE TABLE IF NOT EXISTS menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            name TEXT NOT NULL,
            price_500g TEXT,
            price_1kg TEXT,
            price TEXT,
            unit TEXT
        )
    """)

    # Contact enquiries table
    c.execute("""
        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            message TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Testimonials table
    c.execute("""
        CREATE TABLE IF NOT EXISTS testimonials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            review TEXT,
            rating INTEGER,
            location TEXT
        )
    """)

    # Seed menu only if empty
    c.execute("SELECT COUNT(*) FROM menu_items")
    if c.fetchone()[0] == 0:
        snacks = [
            ("Snacks", "Poha Chivda",          "₹250", "₹450", None, "per pack"),
            ("Snacks", "Makai Poha Chivda",     "₹150", "₹250", None, "per pack"),
            ("Snacks", "Chakli",                "₹300", "₹550", None, "per pack"),
            ("Snacks", "Palak Sticks",          "₹250", "₹400", None, "per pack"),
            ("Snacks", "Namkeen Sakarpade",     "₹250", "₹400", None, "per pack"),
            ("Snacks", "Peri Peri Sakarpade",   "₹250", "₹450", None, "per pack"),
            ("Snacks", "Churma Laddoo",         "₹350", "₹600", None, "per pack"),
        ]
        lunch = [
            ("Lunch/Dinner", "Thepla / Dashmi",          None, None, "₹15",  "per piece"),
            ("Lunch/Dinner", "Aloo Paratha",              None, None, "₹120", "2 pc"),
            ("Lunch/Dinner", "Paneer Paratha",            None, None, "₹160", "2 pc"),
            ("Lunch/Dinner", "Rava Dhokla",               None, None, "₹350", "1 kg"),
            ("Lunch/Dinner", "Safed Dhokla",              None, None, "₹400", "1 kg"),
            ("Lunch/Dinner", "Vati Dal Khaman",           None, None, "₹450", "1 kg"),
            ("Lunch/Dinner", "Pav Bhaji",                 None, None, "₹120", "2 Pav"),
            ("Lunch/Dinner", "Misal Pav",                 None, None, "₹70",  ""),
            ("Lunch/Dinner", "Vadapav",                   None, None, "₹20",  ""),
            ("Lunch/Dinner", "Samosa",                    None, None, "₹20",  ""),
            ("Lunch/Dinner", "Dabeli",                    None, None, "₹60",  ""),
            ("Lunch/Dinner", "Idli",                      None, None, "₹50",  "4 pc / plate"),
            ("Lunch/Dinner", "Uttapam",                   None, None, "₹100", "2 pc / plate"),
            ("Lunch/Dinner", "Meduwada",                  None, None, "₹100", "4 pc / plate"),
            ("Lunch/Dinner", "Bread Pakoda",              None, None, "₹25",  ""),
        ]
        extra = [
            ("Additional", "Frankie",                       None, None, "₹60",  "1 pc"),
            ("Additional", "Ragda Pattis",                  None, None, "₹60",  "2 pc"),
            ("Additional", "Dahi Vada",                     None, None, "₹50",  "2 pc"),
            ("Additional", "Handvo",                        None, None, "₹100", ""),
            ("Additional", "Cheese Chilly Sandwich",        None, None, "₹65",  ""),
            ("Additional", "Dal Batti with Chaas",          None, None, "₹180", "4 pc"),
            ("Additional", "Chole Puri with Chaas",         None, None, "₹100", ""),
            ("Additional", "Chole Paneer with 2 Paratha",   None, None, "₹130", ""),
            ("Additional", "Paneer Sabji with 2 Paratha",   None, None, "₹150", ""),
            ("Additional", "Cheese Kofta with 2 Paratha",   None, None, "₹150", ""),
            ("Additional", "Paneer Kofta with 2 Paratha",   None, None, "₹150", ""),
            ("Additional", "Pulao with Raita",              None, None, "₹120", ""),
            ("Additional", "Dal Fry with Jeera Rice",       None, None, "₹120", ""),
            ("Additional", "Dal Fry with 2 Paratha",        None, None, "₹120", ""),
            ("Additional", "Extra Paratha / Butter Pav",    None, None, "₹10",  ""),
        ]
        c.executemany(
            "INSERT INTO menu_items (category, name, price_500g, price_1kg, price, unit) VALUES (?,?,?,?,?,?)",
            snacks + lunch + extra
        )

    # Seed testimonials
    c.execute("SELECT COUNT(*) FROM testimonials")
    if c.fetchone()[0] == 0:
        reviews = [
            ("Priya Mehta",   "The tiffin service is amazing! Every day feels like ghar ka khana. 5 stars!", 5, "Andheri"),
            ("Rahul Shah",    "Chakli and Poha Chivda are absolutely delicious. Ordered 2 kgs and finished in 3 days!", 5, "Borivali"),
            ("Sneha Joshi",   "Best homemade food in Mumbai. Archita didi's Paneer Paratha is our family favourite!", 5, "Malad"),
            ("Kavita Patel",  "Very hygienic, reasonable pricing, and delivery is always on time. Highly recommended!", 5, "Kandivali"),
        ]
        c.executemany(
            "INSERT INTO testimonials (customer_name, review, rating, location) VALUES (?,?,?,?)",
            reviews
        )

    conn.commit()
    conn.close()

# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────

@app.route("/")
def index():
    """Main homepage."""
    return render_template("index.html")


@app.route("/api/menu")
def api_menu():
    """REST API: Return all menu items as JSON."""
    conn = get_db()
    rows = conn.execute("SELECT * FROM menu_items ORDER BY category, id").fetchall()
    conn.close()
    menu = {}
    for row in rows:
        cat = row["category"]
        if cat not in menu:
            menu[cat] = []
        menu[cat].append({
            "id":         row["id"],
            "name":       row["name"],
            "price_500g": row["price_500g"],
            "price_1kg":  row["price_1kg"],
            "price":      row["price"],
            "unit":       row["unit"],
        })
    return jsonify(menu)


@app.route("/api/testimonials")
def api_testimonials():
    """REST API: Return testimonials as JSON."""
    conn = get_db()
    rows = conn.execute("SELECT * FROM testimonials").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/api/enquiry", methods=["POST"])
def api_enquiry():
    """REST API: Save a contact enquiry."""
    data = request.get_json()
    name    = data.get("name", "").strip()
    phone   = data.get("phone", "").strip()
    message = data.get("message", "").strip()
    if not name or not phone:
        return jsonify({"success": False, "error": "Name and phone are required."}), 400
    conn = get_db()
    conn.execute(
        "INSERT INTO enquiries (name, phone, message) VALUES (?,?,?)",
        (name, phone, message)
    )
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "Enquiry saved. We'll contact you soon!"})


# ─────────────────────────────────────────────
# Entry Point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    init_db()
    print("\n✅ Database initialised successfully!")
    print("🚀 Starting Rasoi Treats server...")
    print("🌐 Open: http://127.0.0.1:5000\n")
    app.run(debug=True)
