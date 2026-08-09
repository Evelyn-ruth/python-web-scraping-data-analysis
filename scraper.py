import requests
from bs4 import BeautifulSoup
import pandas as pd

# This list will hold all the quotes we collect
all_quotes = []

# The first page of the website
url = "https://quotes.toscrape.com"

# Keep visiting pages until there are no more
while url:

    print(f"Scraping: {url}")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    # Go through every quote on the page
    for quote in quotes:

        text = quote.find("span", class_="text").get_text(strip=True)

        author = quote.find("small", class_="author").get_text(strip=True)

        tags = ", ".join(
            tag.get_text(strip=True)
            for tag in quote.find_all("a", class_="tag")
        )

        all_quotes.append({
            "Quote": text,
            "Author": author,
            "Tags": tags
        })

    # Look for the Next button
    next_button = soup.find("li", class_="next")

    if next_button:
        next_page = next_button.find("a")["href"]
        url = "https://quotes.toscrape.com" + next_page
    else:
        url = None

# Convert everything into a DataFrame
df = pd.DataFrame(all_quotes)

# Save CSV
df.to_csv("quotes.csv", index=False)

# Save Excel
df.to_excel("quotes.xlsx", index=False)

print("\nFinished!")
print(f"Collected {len(df)} quotes.")