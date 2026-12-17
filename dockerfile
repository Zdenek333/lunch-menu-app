# Základ: malý Linux s Pythonem 3.15
FROM python:3.15-slim
# Pracovní složka uvnitř kontejneru
WORKDIR /app
# Seznam knihoven a jejich instalace
# (zvlášť, aby se po změně kódu neinstalovaly znovu)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Zbytek projektu
COPY . .
# Příkaz, který se provede po spuštění kontejneru
CMD ["fastapi", "run", "main.py", "--port", "8000"]