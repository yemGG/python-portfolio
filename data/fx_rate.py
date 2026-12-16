import os
import requests

import sys
url = "http://data.fixer.io/api/latest?access_key=" + os.environ["FIXER_API_KEY"]

response = requests.get(url)
json_verisi = response.json()

print(json_verisi["rates"]["TRY"] / json_verisi["rates"]["USD"])