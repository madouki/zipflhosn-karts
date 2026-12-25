import subprocess,time
from playwright.sync_api import sync_playwright
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64; Xbox; Xbox One) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0'
def rss():
    o=subprocess.run("ps -eo rss,args | grep -- '--type=renderer' | grep -v grep | sort -n | tail -1",shell=True,capture_output=True,text=True).stdout.split();return int(o[0])//1024 if o else 0
