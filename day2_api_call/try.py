import requests
import json

def get_weather(city,lat,lon):
    url=f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto"
    try:
        response=requests.get(url,timeout=10)
        response.raise_for_status()
        data=response.json()
        current=data.get("current_weather",{})
        return{
            "city":city,
            "temp":current.get("temperature"),
            "weather":"自行判断"
        }
    except Exception as e:
        print("error",e)

if __name__=="__main__":
    cities = [
        ("Beijing", 39.9042, 116.4074),
        ("Shanghai", 31.2304, 121.4737),
        ("Guangzhou", 23.1291, 113.2644),
        ("Shenzhen", 22.5431, 114.0579),
    ]
    result=[]
    for city,lat,lon in cities:
        result.append(get_weather(city,lat,lon))
    with open(r"D:\Ai-learning\new learn\day2_api_call\weather1.json","w",encoding="utf-8")as f:
        json.dump(result,f,ensure_ascii=False,indent=4)
