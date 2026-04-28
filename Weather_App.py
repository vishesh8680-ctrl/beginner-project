import requests
import json
import win32com.client as wincom

city = input("Enter the name of the city : ")
url = f"https://api.weatherapi.com/v1/current.json?key=276b081f510240efacc155640262403&q={city}"
r = requests.get(url)
print(r.text)
wdic = json.loads(r.text)
w = wdic["current"]["temp_c"]
speaker = wincom.Dispatch("SAPI.SpVoice")
speaker.Speak(f"The Current weather in {city} is {w} degrees")