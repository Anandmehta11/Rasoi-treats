# 🌿 Rasoi Treats — Complete Setup Guide
## How to Run Your Website (Step by Step)

---

## 📁 Project Structure

```
rasoi_treats/
├── app.py              ← Flask server (Python backend)
├── requirements.txt    ← Python packages list
├── rasoi_treats.db     ← SQLite database (auto-created)
├── templates/
│   └── index.html      ← Main website page (HTML)
└── static/
    ├── css/
    │   └── style.css   ← All styling (Gold/Beige Indian theme)
    └── js/
        └── main.js     ← JavaScript (menu tabs, form, animations)
```

---

## ✅ STEP 1 — Install Python

Download Python from: https://www.python.org/downloads/
- Choose version **3.10 or higher**
- ✅ Check "Add Python to PATH" during installation

Verify installation:
```bash
python --version
```
Expected output: `Python 3.10.x` or higher

---

## ✅ STEP 2 — Install Flask

Open your Terminal (CMD on Windows / Terminal on Mac):
```bash
pip install flask
```

---

## ✅ STEP 3 — Run the Website

Navigate to the project folder:
```bash
cd rasoi_treats
```

Start the Flask server:
```bash
python app.py
```

You will see:
```
✅ Database initialised successfully!
🚀 Starting Rasoi Treats server...
🌐 Open: http://127.0.0.1:5000
```

---

## ✅ STEP 4 — Open in Browser

Open your browser and go to:
```
http://127.0.0.1:5000
```

🎉 Your website is live!

---

## 🗃️ How the Database (SQLite) Works

The database file `rasoi_treats.db` is created automatically when you first run `app.py`.

It contains **3 tables**:

| Table         | Purpose                         |
|---------------|---------------------------------|
| `menu_items`  | All food items with prices      |
| `testimonials`| Customer reviews                |
| `enquiries`   | Contact form submissions        |

To view stored enquiries, run:
```bash
python -c "
import sqlite3
conn = sqlite3.connect('rasoi_treats.db')
rows = conn.execute('SELECT * FROM enquiries').fetchall()
for r in rows:
    print(r)
"
```

---

## 🔌 API Endpoints (REST API)

| Method | URL               | What it does                    |
|--------|-------------------|---------------------------------|
| GET    | `/`               | Loads the homepage              |
| GET    | `/api/menu`       | Returns all menu items as JSON  |
| GET    | `/api/testimonials` | Returns reviews as JSON       |
| POST   | `/api/enquiry`    | Saves a contact form enquiry    |

Test the menu API in browser:
```
http://127.0.0.1:5000/api/menu
```

---

## 🛠️ Tech Stack Explained

| Technology | Role in This Project |
|------------|----------------------|
| **Python** | Core programming language |
| **Flask**  | Web server — handles URLs & routes |
| **SQLite** | Database — stores menu, reviews, enquiries |
| **HTML**   | Website structure |
| **CSS**    | Styling — gold/beige Indian premium theme |
| **JavaScript** | Menu tabs, API calls, form submission, animations |
| **REST API** | `/api/menu`, `/api/testimonials`, `/api/enquiry` |

---

## 🌐 Deploy Online (Make it live on Internet)

### Option A — Railway (Free, Easiest)
1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub"
4. Upload your project
5. Set start command: `python app.py`
6. Get a public URL like: `rasoi-treats.up.railway.app`

### Option B — Render (Free)
1. Go to https://render.com
2. Create new "Web Service"
3. Connect your GitHub repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `python app.py`

### Option C — PythonAnywhere (Free)
1. Go to https://www.pythonanywhere.com
2. Upload project files
3. Set up a Flask web app
4. Free hosting at: `yourusername.pythonanywhere.com`

---

## ❓ Troubleshooting

**Error: `flask not found`**
```bash
pip install flask
```

**Error: `Port already in use`**
```bash
python app.py  # Try closing other programs first
```

**Website not loading:**
- Make sure you typed `http://127.0.0.1:5000` correctly
- Don't use `https://` — use `http://`

---

## 📞 Contact
WhatsApp: [8976211701](https://wa.me/918976211701)
Instagram: [@homemade_rasoi_treats](https://www.instagram.com/homemade_rasoi_treats)
