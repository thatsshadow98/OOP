




import requests



from bs4 import BeautifulSoup

website_url = "https://www.bbc.com/"


response = requests.get(website_url)


print(response)


print(response.status_code)



