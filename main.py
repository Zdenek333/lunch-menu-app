# Lunch menu web app (FastAPI version).
# 5 fake restaurants, 2 dishes each (name, price, tags).
from html import escape

from fastapi import FastAPI, Query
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


def all_tags():
    """Return every tag used in the menu, in alphabetical order."""
    found = set()
    for dishes in restaurants.values():
        for name, price, tags in dishes:
            found.update(tags)
    return sorted(found)


def find_dishes(include, exclude):
    """Return a list of (restaurant, name, price) for dishes that match the checkboxes.

    include: the dish must have ALL of these tags.
    exclude: the dish must have NONE of these tags.
    If both lists are empty, every dish is returned.
    """
    results = []
    for restaurant, dishes in restaurants.items():
        for name, price, tags in dishes:
            has_all_included = all(tag in tags for tag in include)
            has_any_excluded = any(tag in tags for tag in exclude)
            if has_all_included and not has_any_excluded:
                results.append((restaurant, name, price))
    return results


def make_checkboxes(field, ticked):
    """Return HTML with one checkbox per tag. Ticked boxes stay ticked after filtering."""
    boxes = ""
    for tag in all_tags():
        checked = " checked" if tag in ticked else ""
        boxes += (
            f'<label><input type="checkbox" name="{field}" value="{escape(tag)}"{checked}> '
            f"{escape(tag)}</label> "
        )
    return boxes


# This line says: when the browser opens the main page "/", run the function below.
# The ticked boxes are read from the address,
# e.g. http://127.0.0.1:8000/?include=vegan&exclude=nuts
# Query() tells FastAPI that these values come from the address and can repeat.
@app.get("/", response_class=HTMLResponse)
def home(include: list[str] = Query([]), exclude: list[str] = Query([])):
    dishes = find_dishes(include, exclude)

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
          <fieldset>
            <legend>Show only dishes with all of these</legend>
            {make_checkboxes("include", include)}
          </fieldset>
          <fieldset>
            <legend>Hide dishes with any of these</legend>
            {make_checkboxes("exclude", exclude)}
          </fieldset>
          <button type="submit">Filter</button>
        </form>
        <ul>{items}</ul>
      </body>
    </html>
    """
