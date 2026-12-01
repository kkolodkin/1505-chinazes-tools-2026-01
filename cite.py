import requests
url = 'http://api.quotable.io/random'
def run():
    response = requests.get(url)
    data = response.json()
    print(data['content'])
    print('-',data['author'])
