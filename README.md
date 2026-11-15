
# Lunch Menu App

# What is this?

# This application shows users offers from restaurants in Brno, with filters. For example, filters such as “No Mushrooms” or “Gluten Free”

# What 4 services does it need?

- Hosting: Hosting is a service that keeps my app running. I can buy it from a provider.
- Database: A database is a place where information is stored. In our app, the database stores information about restaurants in Brno. For example the dish name, price and ingredients.
- Storage: Storage is a space for my files. In our app, the storage holds files in JPG format, for example food photos.
- Authentication: Authentication is a security checkpoint. I must log in to access my files. In our app, the admin must log in to change the menu.

## How to run

- 1.Command: python -m venv venv
- 2.Command: pip install "fastapi[standard]"
- 3.Command: python -m uvicorn main:app --reload