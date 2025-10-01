from selenium import webdriver
from bs4 import BeautifulSoup
import time

# --- Step 1: User input ---
city = input("Enter city: ").strip()

# --- Step 2: Setup Selenium ---
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=options)

# --- Step 3: Construct URL ---
city_formatted = city.lower().replace(" ", "-")
url = f"https://www.holidify.com/places/{city_formatted}/sightseeing-and-things-to-do.html"
driver.get(url)
time.sleep(5)  # wait for JS content

# --- Step 4: Parse HTML ---
soup = BeautifulSoup(driver.page_source, "html.parser")

# --- Step 5: Extract only place names ---
place_names = []
cards = soup.select("div.col-12.col-md-6.pr-md-3")  # each card
for card in cards[:10]:  # top 10 places
    name_tag = card.find("h3") or card.find("a")  # find title
    if name_tag:
        name = " ".join(name_tag.get_text().split())  # clean text
        place_names.append(name)

# --- Step 6: Print as array ---
print(place_names)

# --- Step 7: Close browser ---
driver.quit()
