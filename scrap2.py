import requests
from bs4 import BeautifulSoup
import string
url = "https://moviesda36.com"
subdomains=[]
def moviesda_subdomains():
    unwantedsubdomains=[[' Tamil 2026 Movies (New Page)', 'https://moviesda36.com/moviesda-tamil-movies-2026/'],[' Request a Movie ', 'https://moviesda36.com/page/movie-request/'],[' Tamil Dubbed Movies [Hollywood]', 'https://moviesda36.comhttps://www.isaidub.world/']]
    response = requests.get(url)
    soup = BeautifulSoup(response.text,'html.parser')
    links = soup.find_all("div",class_="f")
    
    for link in links:
        movie = link.find("a")
        
        if movie:
            if link.text == '  Tamil 2026 Movies (New Page)' or link.text == '  Request a Movie ' or link.text == ' Tamil Dubbed Movies [Hollywood]':
                continue
            else:
                subdomains.append([link.text,url+movie.get("href")])
    print(subdomains)
    total_page_and_movielink_scraper()



def total_page_and_movielink_scraper():

    for name,data in subdomains:
        response = requests.get(data)
        soup = BeautifulSoup(response.text,'html.parser')
        page_links = soup.select("ul.pagination li a")
        page_numbers = [int(a.text.strip()) for a in page_links if a.text.strip().isdigit()]
        max_page = max(page_numbers) if page_numbers else 1
        print("Movie links for", name)
        print("Max pages:", max_page)
        for i in range(1,max_page+1):
            page_url = f"{data}?page={i}"
            response = requests.get(page_url)
            soup = BeautifulSoup(response.text,'html.parser')
            if page_url == "https://moviesda36.com/tamil-atoz-movies/?page=1":
                page_url = "https://moviesda36.com/tamil-movies/"
                for letter in string.ascii_lowercase:
                    letter_url = page_url+letter+"/"
                    response = requests.get(letter_url)
                    soup = BeautifulSoup(response.text,'html.parser')
                    links = soup.find_all("div",class_="f")
                    for link in links:
                        movie = link.find("a")
                        if movie:
                            print(link.text,letter_url+movie.get("href"))
            elif page_url == "https://moviesda36.com/tamilrockers-movies/?page=1":
                response = requests.get(page_url)
                soup = BeautifulSoup(response.text,'html.parser')
                links = soup.find_all("p", class_="movie-name")
                for link in links:
                    movie = link.find("a")
                    if movie:
                        print(link.text,page_url+movie.get("href"))
            else:
                links = soup.find_all("div",class_="f")
                for link in links:
                    movie = link.find("a")
                    if movie:
                        print(link.text,url+movie.get("href"))

moviesda_subdomains()