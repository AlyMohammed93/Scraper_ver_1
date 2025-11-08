import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
from urllib.parse import urljoin

#this code scrapes the whole site while handling the pagination of the website
base_url = 'https://books.toscrape.com/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
for i in range(1,51):
    left_url = f'catalogue/page-{i}.html'
    full_url = urljoin(base_url,left_url)
    response = requests.get(full_url,headers=headers)
    html = response.content
    print(f'scraping operation {i} status: ',response.status_code)
    parse_content(html)

#The HTML parser function:
def parse_content(rspnse):
    content = BeautifulSoup(rspnse,'html.parser')
    books = content.select('h3 a')
    prices = content.select('.price_color')
    ratings = content.select('.image_container + p')

    books_list = []
    prices_list = []
    ratings_list = []

    for book in books:
        #print(book.get('title'))
        books_list.append(book.get('title'))
    
    for price in prices:
        #print(price.text)
        prices_list.append(price.text)
    
    for rating in ratings:
        #print(rating.get('class')[1])
        ratings_list.append(rating.get('class')[1])

#converting the scraped data into a convenient dataframe to be loaded into a csv file   
    complete_dict = {'books':books_list,'prices':prices_list,'ratings':ratings_list}
    df = pd.DataFrame.from_dict(complete_dict)
    df['prices']= df['prices'].str.replace('£','').astype(float)
    df.to_csv('output.csv', index=False)
    print('scraping completed, data added to csv file')
#The database connection and data exporting:
    conn = sqlite3.connect('books.db')
    df.to_sql('books',conn,if_exists= 'replace',index=False)
    print('Data loaded into books.db database sucessfully')



#parse_content(html)