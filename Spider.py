import requests
from bs4 import BeautifulSoup

targetUrl = "https://test.com"
defter=[]

def get_source(url):
	response = requests.get(url)
	source = BeautifulSoup(response.text,"html.parser")
	return source
def crawl(url):
	source=get_source(url)
	for link in source.find_all('a') :
		links=link.get["href"]
		if links not in defter:
			defter.append(links)
			print(links)

crawl(targetUrl)

