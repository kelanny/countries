
from pathlib import Path

from imports.region_loader import load_regions
from imports.subregion_loader import load_subregions
from imports.currency_loader import load_currencies
from imports.countries_loader import load_countries
from imports.state_loader import load_states


#region_csv_file = Path("data/regions.csv")
#subregion_csv_file = Path("data/subregions.csv")
#countries_csv_file = Path("data/clean/countries.csv")
state_csv_file = Path("data/states.csv")


if state_csv_file.exists():
    load_states(state_csv_file)
    print("Regions loaded succesfully")
else:
    print("Region data loading unsuccessful!")
