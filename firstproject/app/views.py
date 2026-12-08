from django.shortcuts import render
from django.http import HttpResponse
import requests
import json

def Query_QQQ(request):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/56.0.2924.76 Safari/537.36', "Upgrade-Insecure-Requests": "1","DNT": "1","Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8","Accept-Language": "en-US,en;q=0.5","Accept-Encoding": "gzip, deflate"}
    price=requests.get('https://query2.finance.yahoo.com/v8/finance/chart/SQQQ', headers=headers).json()
    # print(price)
    name, price=price.get('chart').get('result')[0].get('meta').get('symbol'), price.get('chart').get('result')[0].get('meta').get('regularMarketPrice')
    #return HttpResponse('<p>{}<p>'.format(price))
    return HttpResponse('<H1>Ticker:{0}---Price:{1}</H1>'.format(name, price))
# Create your views here.
