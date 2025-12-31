import requests
API_KEY="7a3e6015e5b82781fe2389a3fe7176b1"

def get_data(place,days):
    url= f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response=requests.get(url)
    content=response.json()
    # print(len(content["list"]))
    list_content=content['list'][:8*days]
    return list_content


if "__main__"==__name__:
    print(get_data(place="Tokyo",days=2))