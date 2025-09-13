import requests
from bs4 import BeautifulSoup

def scrape_site_songs():
    url = "https://soccergaming.com/ea-reveals-the-sounds-of-fc-26/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return []
    
    soup = BeautifulSoup(response.content, 'html.parser')
    songs = []

    # Locate the section containing the songs(table in our case)
    table_body = soup.find('tbody')
    if not table_body:
        print("No table body found on the webpage.")
        return songs
    
    for row in table_body.find_all('tr'):
        cols = row.find_all('td')
        if len(cols) >= 2:
            title = cols[0].get_text(strip=True)
            artist = cols[1].get_text(strip=True)
            songs.append({"title":title,
                           "artist":artist})
            
    return songs
