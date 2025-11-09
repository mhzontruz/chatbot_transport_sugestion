pip install -q -U "google-genai>=1.0.0"
from google import genai
from IPython.display import Markdown

# masukan API key kalian
client = genai.Client(api_key='AIzaSssssssssssssssssssssssssssssssss')

model_id= 'gemini-2.5-flash'

#cek list model dari gemini
for m in client.models.list():
  print(m.name)

# generate data armada & standard konsumsi bahan bakar
prompt= 'berdasarkan table armada, buatkan table  standard_konsumsi_bahan_bakar yang terdiri dari fiel id, id_armada (merefrensi ke id_armada di table armada), standard_konsumsi. berikan sampling 20 data armada & standard konsumsi bahan bakar atau row permasing-masing armada. untuk field standard konsumsi di isi dengan standard konsumsi liter per kilometer. buatkan dengan format sql statement create serta insert ke database' # dengan prompt
response = client.models.generate_content(
  model=model_id,
  #contents=[img, prompt]
  contents=[prompt]
)
Markdown(response.text)

# generate data lokasi armada
prompt= 'buatlah data dalam bentuk table dengan nama lokasi_armada yang terdiri dari field id, id_armada, description_lokasi, latitude dan longitude. untuk id_armada di isi merujuk ke table armada yang sebelumnya anda buat. buatkan 20 sampling data atau 1 lokasi permasing armada. untuk lokasi mencakup area jabodetabek 15 lokasi dan luar jabodetabek 5 lokasi. untuk latitude & longitude lokasi simpan di fiel latitude & longitude' # dengan prompt
model_id='gemini-2.5-flash'
response = client.models.generate_content(
  model=model_id,
  contents=[prompt]
)

Markdown(response.text)