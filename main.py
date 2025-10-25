
import requests
from bs4 import BeautifulSoup
import re

PROFILE_URL = "https://www.codechef.com/users/yuvashri_25"  

USERNAME = PROFILE_URL.rstrip('/').split('/')[-1]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/141.0.7390.54 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
}
response = requests.get(PROFILE_URL, headers=headers)

if response.status_code != 200:
    print(f"Failed to access data for URL {PROFILE_URL} (Status: {response.status_code})")
    exit()

soup = BeautifulSoup(response.content, 'html.parser')

def extract_int(text):
    try:
        return int(text.replace(',', '').strip())
    except:
        return 0

total_solved = 0
for text in soup.stripped_strings:
    if "Total Problems Solved:" in text:
        try:
            number = text.split("Total Problems Solved:")[1].strip()
            total_solved = extract_int(number)
            break
        except:
            continue

badges = []
for div in soup.find_all('div'):
    text = div.get_text().strip()
    if 'badge' in text.lower():
        badge_parts = [part.strip() for part in text.split('\n') if part.strip()]
        for part in badge_parts:
            if 'badge' in part.lower() and part.lower() != 'badges':
                badges.append(part)
badges = list(set(badges)) 

difficulty_counts = {"Easy": 0, "Medium": 0, "Hard": 0}
try:
    rows = soup.select(".rating-data-section.problems-solved .table tbody tr")
    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 2:
            diff = cols[0].text.strip()
            count = extract_int(cols[1].text.strip())
            if diff in difficulty_counts:
                difficulty_counts[diff] = count
except:
    pass

# Collect data
profile_data = {
    "Username": USERNAME,
    "Profile_URL": PROFILE_URL,
    "Total_Solved": total_solved,
    "Badges": badges,
    "Difficulty_Counts": difficulty_counts
}

# Display Results
print(f"Profile URL: {profile_data['Profile_URL']}")
print(f"Username: {profile_data['Username']}")
print(f"Total Problems Solved: {profile_data['Total_Solved']}")
if profile_data['Badges']:
    print("\nBadges:")
    for badge in profile_data['Badges']:
        print(f"- {badge}")
