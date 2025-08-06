# This script scrapes hotel data from a Booking.com search results page URL provided by the user.
# It extracts hotel name, location, price, rating, score, review, and link, then saves the data to a CSV file.

import requests
from bs4 import BeautifulSoup
import lxml
import csv

url_text= 'https://www.booking.com/searchresults.en-gb.html?ss=Ella%2C+Sri+Lanka&ssne=Nochchiyagama&ssne_untouched=Nochchiyagama&efdco=1&label=en-lk-booking-desktop-AxWssm*q037e5n2L7CyVPwS652796017434%3Apl%3Ata%3Ap1%3Ap2%3Aac%3Aap%3Aneg%3Afi%3Atikwd-65526620%3Alp9069437%3Ali%3Adec%3Adm&aid=2311236&lang=en-'


def web_scrapper(web_url, file_name):
    print('Thank you sharing the url and file name')
    
    header = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
    }

    response = requests.get(web_url, headers=header)

    if response.status_code == 200:
        print('Connected to the website')
        html_content = response.text

        soup = BeautifulSoup(html_content, 'lxml')
        hotel_divs = soup.find_all('div', role="listitem")

        with open(file_name + '.csv', 'w', newline='', encoding='utf-8') as file_csv:
            writer = csv.writer(file_csv)
            writer.writerow(['hotel_name', 'location', 'price', 'rating', 'score', 'review', 'Link'])

            for hotel in hotel_divs:
                hotel_name_div = hotel.find('div', class_="b87c397a13 a3e0b4ffd1")
                hotel_name = hotel_name_div.text.strip() if hotel_name_div else "N/A"

                hotel_location_span = hotel.find('span', class_="d823fbbeed f9b3563dd4")
                hotel_location = hotel_location_span.text.strip() if hotel_location_span else "N/A"

                hotel_price_span = hotel.find('span', class_="b87c397a13 f2f358d1de ab607752a2")
                hotel_price = hotel_price_span.text.strip().replace('LKRÂ', '') if hotel_price_span else "N/A"

                rating_div = hotel.find('div', class_="f63b14ab7a f546354b44 becbee2f63")
                hotel_rating = rating_div.text.strip() if rating_div else "N/A"

                score_div = hotel.find('div', class_="f63b14ab7a dff2e52086")
                hotel_score = score_div.text.strip() if score_div else "N/A"

                review_div = hotel.find('div', class_="fff1944c52 fb14de7f14 eaa8455879")
                hotel_review = review_div.text.strip() if review_div else "N/A"

                hotel_link_tag = hotel.find('a', href=True)
                hotel_link = hotel_link_tag['href'] if hotel_link_tag else "N/A"

                writer.writerow([hotel_name, hotel_location, hotel_price, hotel_rating, hotel_score, hotel_review, hotel_link])

    else:
        print(f'Connection failed! {response.status_code}')


if __name__ == '__main__':
    url = input('Please enter the url : ')
    file_name = input('Please give the file name (without extension): ')
    web_scrapper(url, file_name)