#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct  1 01:12:05 2024

@author: alam
"""
import requests
import sys
import re
from urllib.request import urlopen
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import os
import time
start = time.time()

#url='ftps://cddis.nasa.gov/archive/gnss/data/daily/2019/185/19o/'
#os.system('wget --ftp-user esfhan.kherani@inpe.br --ftp-password Fatimamaryam21$ -r '+url)
#url = 'https://cddis.nasa.gov/archive/gnss/data/daily/2019/185/19o/'
#url='https://gage-data.earthscope.org/archive/gnss/rinex/obs/2019/185'
#url='https://ncedc.org/gps/highrate/rinex/2019/2019.185/'
#url='https://geoftp.ibge.gov.br/informacoes_sobre_posicionamento_geodesico/rbmc/dados/2019/024/'
url='https://geoftp.ibge.gov.br/informacoes_sobre_posicionamento_geodesico/rbmc/dados_RINEX3/2019/025/'
response = requests.get(url,params={})
soup = BeautifulSoup(response.text,'html.parser')
#print (soup)
fl=[]
for tag in soup.find_all("a") :
    fn=str(tag.get('href'))
    # print (fn)
    if np.char.find(fn,'.zip')>0 or np.char.find(fn,'.Z')>0 or np.char.find(fn,'.gz')>0:
        print ('found the RINEX files')
        fl.append(fn)

dir_s=url[-9:-5]+'_'+url[-4:-1]+'_RX3'
#dir_s='ncedc.2019.185'
os.system('mkdir '+dir_s)

for fn in fl:
    r=requests.get(url+fn)
    with open(os.path.join(dir_s,fn), 'wb') as fd:
        for chunk in r.iter_content(chunk_size=1000):
            fd.write(chunk)
    print ('File '+fn+' is available')

fd.close()

import time
end = time.time()
print(end - start)
# import urllib.request
# urllib.request.urlretrieve(url, filename=fl[0])
