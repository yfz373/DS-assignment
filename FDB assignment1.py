from bs4 import BeautifulSoup
import requests
import re
import pandas as pd

# Downloading data
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9'
}

url = "https://brawlstars.fandom.com/wiki/R-T"
try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
except requests.RequestException as e:
    print(f"Error fetching page: {e}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

# Extract the main title (R-T)
title = soup.find('h1', class_='page-header__title')
if title:
    title = title.find('span', class_='mw-page-title-main').get_text().strip()
else:
    title = "R-T"

# Extract trait information
trait = ""
trait_heading = soup.find('h2', string=lambda x: x and 'Trait' in x)
if trait_heading:
    trait_div = trait_heading.find_next('div', class_='quote-block')
    if trait_div:
        trait = trait_div.get_text().strip().replace('"', '')

# Extract attacks
attacks = []
attack_heading = soup.find('h2', string=lambda x: x and 'Attacks' in x)
if attack_heading:
    attack_div = attack_heading.find_next('div', class_='quote-block')
    if attack_div:
        attacks.append(attack_div.get_text().strip().replace('"', ''))

# Extract supers
supers = []
super_heading = soup.find('h2', string=lambda x: x and 'Supers' in x)
if super_heading:
    super_div = super_heading.find_next('div', class_='quote-block')
    if super_div:
        supers.append(super_div.get_text().strip().replace('"', ''))

# Extract star powers
star_powers = []
star_power_heading = soup.find('span', id='Star_Powers')
if star_power_heading:
    star_power_div = star_power_heading.find_next('div', class_='quote-block')
    if star_power_div:
        star_powers.append(star_power_div.get_text().strip().replace('"', ''))
else:
    # Alternative search for star powers
    star_power_heading = soup.find('h2', string=lambda x: x and 'Star Power' in x)
    if star_power_heading:
        star_power_div = star_power_heading.find_next('div', class_='quote-block')
        if star_power_div:
            star_powers.append(star_power_div.get_text().strip().replace('"', ''))

# Create a DataFrame with the extracted data
data = {
    'title': [title],
    'trait': [trait],
    'attacks': ['; '.join(attacks)],
    'supers': ['; '.join(supers)],
    'star powers': ['; '.join(star_powers)]
}

df = pd.DataFrame(data)
print("\nExtracted Data:")
print(df.to_string(index=False))

# Save main data to CSV
df.to_csv('brawlstars_r-t.csv', index=False, encoding='utf-8')
print("\nMain data saved to brawlstars_r-t.csv")

# Create verification table
verification_data = {
    'Section': ['Title', 'Trait', 'Attack', 'Super', 'Star Power'],
    'Content': [
        title,
        trait if trait else 'Not found',
        attacks[0] if attacks else 'Not found',
        supers[0] if supers else 'Not found',
        star_powers[0] if star_powers else 'Not found'
    ]
}

verification_df = pd.DataFrame(verification_data)

# Append verification table to the same CSV file
with open('brawlstars_r-t.csv', 'a', encoding='utf-8') as f:
    f.write('\n\n')  # Add some space between tables
    f.write('VERIFICATION TABLE\n')
    verification_df.to_csv(f, index=False)

print("Verification table appended to brawlstars_r-t.csv")

# Print verification table to console
print("\n" + "="*80)
print("VERIFICATION TABLE")
print("="*80)

verification_data = {
    'Section': ['Title', 'Trait', 'Attack', 'Super', 'Star Power'],
    'Content': [
        title,
        trait if trait else 'Not found',
        attacks[0] if attacks else 'Not found',
        supers[0] if supers else 'Not found',
        star_powers[0] if star_powers else 'Not found'
    ]
}

verification_df = pd.DataFrame(verification_data)
print(verification_df.to_string(index=False))

# Alternative: Print as a formatted table without pandas
print("\n" + "="*80)
print("FORMATTED VERIFICATION TABLE")
print("="*80)

# Create a simple formatted table
max_section_width = max(len("Section"), max(len(section) for section in verification_data['Section']))
max_content_width = max(len("Content"), max(len(content) for content in verification_data['Content']))

# Print header
print(f"| {'Section':<{max_section_width}} | {'Content':<{max_content_width}} |")
print(f"|{'-' * (max_section_width + 2)}|{'-' * (max_content_width + 2)}|")

# Print rows
for section, content in zip(verification_data['Section'], verification_data['Content']):
    print(f"| {section:<{max_section_width}} | {content:<{max_content_width}} |")