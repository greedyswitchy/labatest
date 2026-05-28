import time
import requests
URL = "http://web_app:5000/"
print("start...", flush=True)

while True:
	try:
		response = requests.get(URL, timeout=10)
		print(f"(answer) Server otvetil: {response.status_code} | {response.text}", flush=True)
	except Exception as e:
		print(f"(error) Server ne dal otvet: {e}", flush=True)

	time.sleep(10)
