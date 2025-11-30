import requests
url = "https://httpbin.org/ip"
proxies = {
    "http": "http://95.173.218.66:8082",
    "https": "http://95.173.218.66:8082",
}
resp = requests.get(url, proxies=proxies, timeout=10)
print(resp.status_code, resp.text)