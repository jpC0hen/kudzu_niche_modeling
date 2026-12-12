import requests, re, warnings, urllib.request, os
from bs4 import BeautifulSoup


base_url = "https://www.ncei.noaa.gov/data/normals-monthly/2006-2020/access/"
download_path = "d:\\monthly_climate_data"

response = requests.get(base_url)

if response.status_code == 200: 
    soup = BeautifulSoup(response.text, 'html.parser')


csv_tags = soup.find_all(href=re.compile("\.csv"))
if len(csv_tags) < 1:
    raise ValueError('no csvs found?')
for tag in csv_tags: 
    if len(tag.contents) > 1:
        raise ValueError(f'more than one csv: {tag.contents}')
    elif len(tag.contents) < 1:
        raise ValueError("passed empty list when running through csv names")
        

    src_url = base_url + tag.contents[0]

    urllib.request.urlretrieve(src_url, os.path.join(download_path, tag.contents[0]))
        