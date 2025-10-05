# 📦 Flask Inventory Management System  

A simple **Flask-based Inventory Management System** for managing products, stock levels, and low-stock alerts.  
This project is built with **Flask, SQLAlchemy, WTForms, Bootstrap 5, and Flask-Login**.  

---

## 🚀 Features
- User Authentication (Register, Login, Logout)  
- Add, Edit, Delete Products  
- Track Stock In/Out  
- Low-stock alerts (products with quantity < 5)  
- Flash messages with Bootstrap alerts  
- Responsive UI with Bootstrap  

---

## 📂 Project Structure
```
flask_inventory/
│── app.py              # Main Flask application
│── models.py           # Database models
│── forms.py            # WTForms for product & stock
│── database.db         # SQLite database (auto-created)
│── static/
│   └── style.css       # Custom CSS (optional)
│── templates/
│   ├── base.html       # Main layout with navbar & flash messages
│   ├── index.html      # Product list
│   ├── add_product.html# Add product form
│   ├── edit_product.html# Edit product form
│   ├── stock.html      # Stock in/out form
│   ├── login.html      # Login page
│   └── register.html   # Register page
```
---

## ⚙️ Installation & Setup

1. **Clone repo & move inside**  
   ```bash
   git clone https://github.com/your-username/flask-inventory.git
   cd flask-inventory
   ```

2. **Create & activate virtual environment**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate    # Windows
   ```

3. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database**  
   ```bash
   python
   >>> from app import db
   >>> db.create_all()
   >>> exit()
   ```

5. **Run the app**  
   ```bash
   python app.py
   ```

6. Open browser → [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🧑‍💻 Tech Stack
- Python 3.x  
- Flask  
- Flask-SQLAlchemy  
- Flask-WTF  
- Flask-Login  
- Bootstrap 5  

---

## 🔒 Authentication
- New users must **Register** before login.  
- Only authenticated users can add/edit/delete products or update stock.  
- Unauthenticated users can only **view products**.  

---

## 📸 Screenshots (Example)
- **Dashboard:** View all products with stock status.  
- **Add Product:** Form for new product.  
- **Stock In/Out:** Update stock levels.  
- **Authentication:** Register/Login pages.  

---

## 🏗 Future Enhancements
- Role-based access (Admin, Staff)  
- Export inventory data (CSV, PDF)  
- Email notifications for low stock  
- REST API for integration with other systems  

---

## 👨‍💻 Author
Developed by **Your Name**  