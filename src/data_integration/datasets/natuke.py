"""NatUKE dataset for NaTUKE 2.0.

Turns the NatUKE data (papers + their 5 properties) into FranK's format
(map.csv, enriched.csv). Template: chembl.py in the same folder.

TODO:
- find the NatUKE source data (github.com/AKSW/natuke, NuBBE-KG)
- user = paper (DOI), item = property value (e.g. "antifungal")
- the 5 properties: compound name, bioactivity, species, collection site, isolation type
- register in dataset2class.py once the class exists
"""
