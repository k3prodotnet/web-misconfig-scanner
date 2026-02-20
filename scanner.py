import requests

COMMON_PATHS = [
    "/.env",
    "/config.php",
    "/backup.zip",
    "/.git/",
    "/phpinfo.php"
]

def scan(target):
    if not target.startswith("http"):
        target = "http://" + target

    print(f"\nScanning: {target}\n")

    for path in COMMON_PATHS:
        url = target + path
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                print(f"[!] Found: {url}")
        except:
            pass

if __name__ == "__main__":
    target = input("Enter target URL: ")
    scan(target)