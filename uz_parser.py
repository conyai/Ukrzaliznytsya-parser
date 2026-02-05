import numpy as np
import pandas as pd
import requests
import time
from datetime import datetime

url = 'https://uz-vezemo.uz.gov.ua/delayform'
end_date = datetime.strptime('2026-02-14', '%Y-%m-%d')

resp = pd.read_html(url)
df = pd.DataFrame(resp[0])

now = datetime.now()
df['Date'] = now

df.to_csv('uz.csv', encoding='utf-16')

while now < end_date:
                            # read the old file
    df1 = pd.read_csv('uz.csv', index_col=0, encoding='utf-16')
                            # parse new data
    resp = pd.read_html(url)
    df2 = pd.DataFrame(resp[0])
                            # adding a Date column
    now = datetime.now()
    df2['Date'] = now
                            # merge dataframes
    df3 = pd.concat([df1, df2])
    print(df3.iloc[-1])
                            # create an updated file
    df3.to_csv('uz.csv', encoding='utf-16')
                            # waiting
    t = 4*60*60
    time.sleep(t)