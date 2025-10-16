import time
import requests

time.sleep(3)  # ждём пока сервер запустится

url = "http://server:5000/file"
print(f"Запрашиваем файл у сервера: {url}")

try:
    response = requests.get(url)
    response.raise_for_status()
    print("Содержимое файла от сервера:")
    print(response.text)
except Exception as e:
    print("Ошибка при обращении к серверу:", e)
