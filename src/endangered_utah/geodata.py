# %%
# Cell 1: Imports
import geopandas as gpd
import pandas as pd
import requests

# %%
#Cell 2: PADUS Data
#Import
gdb_path = "data/PADUS_UT.gdb"

#Explore Layers
print(gpd.list_layers(gdb_path))
for layer_name in gpd.list_layers(gdb_path)["name"]:
    print(layer_name + ":")
    print(gpd.read_file(gdb_path, layer=layer_name).head())

# %%
#Cell 3: GBIF Fetch
url = "https://api.gbif.org/v1/occurrence/search"
query_params = {
    "acceptedTaxonKey": 2437235,
    "hasCoordinate": "true",
    "limit": 300,
}

all_records = []
offset = 0
while True:
    page = requests.get(url, params={**query_params, "offset": offset}).json()
    all_records.extend(page["results"])
    if page["endOfRecords"]:
        break
    offset += 300

# print(f"Number of records fetched: {len(all_records)}")
# print(all_records[0])

# %%
#Cell 4: Save GBIF Data to CSV

gbif_normalized = pd.json_normalize(all_records)
gbif_normalized.to_csv("data/gbif_cynomys_parvidens.csv", index=False)
print("GBIF data saved to data/gbif_cynomys_parvidens.csv")

# %%
#Cell 5: Load GBIF Data from CSV
gbif_dataframe = pd.read_csv("data/gbif_cynomys_parvidens.csv")
print(gbif_dataframe.columns)
print(gbif_dataframe.shape)
print(gbif_dataframe.head())