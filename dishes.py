import requests

url =" https://api.wepro.uz/sandbox/dishes"
print(url)
response = requests.get(url)

print("Status code:", response.status_code)
if response.status_code == 200:
    data = response.json()

    print ("Количество блюд:", data ["count"])
    for dish in data ["dishes"]:
        if dish ["isAvailable"]:
            print("Название :",dish["name"])
            print("Цена:",dish["price"])
            print("-------------------")
else:
    print("Ошибка получение данных")