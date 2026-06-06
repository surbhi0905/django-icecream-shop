# 🍦 ICE SCREAMMM - Artisanal Ice Cream Shop

A premium, responsive web application for an artisanal ice cream shop built with **Django**, **SQLite**, and custom CSS. 

This project features a complete design system overhaul, beautiful hover animations, and a fully functional "Contact Us" form connected to a SQL database.

---

## ✨ Features

*   **Homepage**: A modern hero slider and an interactive grid showcasing signature flavors (such as Madagascar Vanilla, Sicilian Pistachio, and Royal Saffron Kulfi) with badges, reviews, and interactive triggers.
*   **About Us Page**: "Our Story" layout detailing the craft, local dairy partnerships, and core brand values.
*   **Services Page**: A catalog featuring special services including Artisanal Event Catering, Vintage Truck Rental, and the Pint Club monthly subscription.
*   **Contact Us Page**: A functional feedback form with browser validation, success message alerts, and automated message pre-fills.
*   **SQL Database Integration**: All contact submissions are saved to a local SQLite database using Django's ORM and are easily manageable via the Django Admin panel.
*   **Custom Styling**: Tailored vanilla CSS design system featuring custom Google Fonts (`Outfit` & `Playfair Display`), glassmorphism overlays, and smooth transitions.

---

## 🛠️ Tech Stack

*   **Backend Framework**: Django (Python)
*   **Database**: SQLite (SQL database)
*   **Frontend**: HTML5, Vanilla CSS3, Javascript, Bootstrap 5.3 (for grid layout), and Font Awesome 6 (for icons)

---

## 🚀 How to Run the Project Locally

Follow these steps to set up and run the project on your machine:

### 1. Prerequisites
Make sure you have Python installed on your computer.

### 2. Clone the Repository
```bash
git clone https://github.com/surbhi0905/django-icecream-shop.git
cd django-icecream-shop
```

### 3. Run Migrations
Run this command to create the SQL database tables locally:
```bash
python manage.py migrate
```

### 4. Create a Superuser (Optional)
If you want to access the admin panel, create a admin account:
```bash
python manage.py createsuperuser
```

### 5. Start the Server
Start the local development server:
```bash
python manage.py runserver
```

Open your browser and navigate to:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**
