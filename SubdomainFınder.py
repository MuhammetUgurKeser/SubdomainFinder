import requests

def reguest(url):
    try:
        return requests.get("http://"+ url)
    except:
        pass


targetUrl= "google.com"

with open("subdomain.txt","r") as SubFile :
    for i in SubFile:
        word=i.strip()
        testUrl = word + "." + targetUrl
        response = reguest(testUrl)
        if response:
            print("Subdomain found -->" + testUrl)




