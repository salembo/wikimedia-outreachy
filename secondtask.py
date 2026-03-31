import requests 

def url_status(url):
    try:
        response = requests.get(url, timeout=10)
        return response.status_code
    except requests.exceptions.ConnectionError:
        return "DNS Error/ Connection Error"
    except requests.exceptions.Timeout:
        return "Timeout"
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"


with open("Task 2 - Intern.csv", "r", encoding="utf-8") as file:
    next(file)  # Skip the header line
    for line in file:
        url = line.strip()
        status = url_status(url)
        print(f"({status}) {url}")