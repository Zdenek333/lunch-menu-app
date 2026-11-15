# Lunch menu web app (FastAPI version).
# 5 fake restaurants, 2 dishes each (name, price, tags).
from html import escape

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# This creates the web application. Uvicorn (the web server) will look for this "app".
app = FastAPI()

# restaurants is a dictionary. Each value is a list. Each item in the list is a tuple.
restaurants = {
    "Pasta Place": [
        ("Mushroom Risotto", 9.50, ["mushrooms", "dairy"]),
        ("Spaghetti Bolognese", 10.00, ["gluten", "meat"]),
    ],
    "Green Bowl": [
        ("Falafel Wrap", 7.50, ["gluten", "vegan"]),
        ("Quinoa Salad", 8.00, ["vegan", "nuts"]),
    ],
    "Burger Barn": [
        ("Classic Burger", 11.00, ["gluten", "meat"]),
        ("Mushroom Swiss Burger", 12.50, ["gluten", "meat", "mushrooms"]),
    ],
    "Sushi Spot": [
        ("Salmon Roll", 9.00, ["fish"]),
        ("Veggie Roll", 7.00, ["vegan"]),
    ],
    "Taco Town": [
        ("Beef Taco", 6.50, ["meat", "spicy"]),
        ("Mushroom Quesadilla", 8.50, ["mushrooms", "dairy", "gluten"]),
    ],
}


def find_dishes(user_filter):
    """Return a list of (restaurant, name, price) for dishes that match the filter."""
    user_filter = user_filter.strip().lower()

    # Empty filter: show everything.
    if user_filter == "":
        tag = ""
        want_tag = None
    # Find the tag we care about, and whether the dish should have it or not.
    elif user_filter.startswith("no "):
        tag = user_filter[3:].strip()
        want_tag = False
    else:
        tag = user_filter
        want_tag = True

    results = []
    for restaurant, dishes in restaurants.items():
        for name, price, tags in dishes:
            if want_tag is None or (tag in tags) == want_tag:
                results.append((restaurant, name, price))
    return results


# This line says: when the browser opens the main page "/", run the function below.
# "q" is read from the address, e.g. http://127.0.0.1:8000/?q=no+mushrooms
@app.get("/", response_class=HTMLResponse)
def home(q: str = ""):
    dishes = find_dishes(q)

    # Build one <li> line of HTML for each matching dish.
    # escape() makes text safe, so special characters cannot break the page.
    items = ""
    for restaurant, name, price in dishes:
        items += f"<li>{escape(restaurant)}: {escape(name)} - {price:.2f}</li>"
    if not dishes:
        items = "<li>No dishes match your filter.</li>"

    return f"""
    <html>
      <head><title>Lunch menu</title></head>
      <body>
        <h1>Lunch menu</h1>
        <form method="get" action="/">
          <input name="q" value="{escape(q)}" placeholder="for example: no mushrooms or gluten">
          <button type="submit">Filter</button>
        </form>
        <ul>{items}</ul>
      </body>
    </html>
    """
