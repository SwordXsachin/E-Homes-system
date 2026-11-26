# E-Homes – Buy, Rent or Sell Property (Django)

E-Homes is the back end of a property buy, rent and sell system built with Django. It has 8 database models and a Django admin dashboard to manage the data.

> This is a learning project built during my 2-week Django internship at Infolabz IT Services Pvt. Ltd., Ahmedabad (June–July 2024). It has no front-end pages: all data is managed through the Django admin site.

## Features

- 8 Django models connected with foreign keys (Django ORM).
- All models are registered on the Django admin site with custom list views.
- Rentals store start date, end date, transaction date, amount and a status (confirmed / cancelled).

## Models

| Model | What it stores |
| --- | --- |
| User | Email, password, phone, first name, last name |
| PropertyCategory | Category name, for example flat, villa, bungalow |
| City | City name |
| Property | Name, description, category, location, seller, price, bedrooms, city |
| RentedProperty | Property category, user, start date, end date, transaction date, amount, status |
| SoldProperty | Property category, user, transaction date, amount |
| Reviews | Property category, user, rating, comment, date posted |
| FavoriteProperty | User and property category |

## Tech stack

- Python
- Django (ORM and Admin site)
- SQLite (Django default database)

## How to run

1. Install Python 3.10 or newer.
2. Create a virtual environment and install Django:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```

3. Create the database tables:

   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create an admin user:

   ```
   python manage.py createsuperuser
   ```

5. Start the server and open `http://127.0.0.1:8000/admin` in your browser:

   ```
   python manage.py runserver
   ```

## Project structure

```
E-Homes/
├── manage.py
├── requirements.txt
├── ehome_project/   # project settings and urls
└── ehome/           # app: models.py and admin.py
```

## Notes

- This project uses its own simple `User` model for learning. Passwords there are stored as plain text, so it must not be used in a real project.
- The `db.sqlite3` file is not included. It is created when you run `migrate`.

## Author

Kori Sachin Kumar
