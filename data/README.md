# Dataset: CIC-MalMem-2022

The experiments use `Obfuscated-MalMem2022.csv` (58,596 rows: 29,298 benign and 29,298 malware;
55 Volatility-derived features plus `Category` and `Class`). It is not committed here (19 MB).

* Official page: https://www.unb.ca/cic/datasets/malmem-2022.html (Canadian Institute for Cybersecurity, UNB)
* Reference: T. Carrier, P. Victor, A. Tekeoglu, A. H. Lashkari, "Detecting Obfuscated Malware using
  Memory Feature Engineering", ICISSP 2022, pp. 177-188, doi:10.5220/0010908200003120.

Download automatically:

```bash
./scripts/download_data.sh
```

or place the file manually at `data/Obfuscated-MalMem2022.csv` (or set `MALMEM_CSV=/path/to/file.csv`).

Expected SHA-256 of the file used for the reported results:
`624ecb6c9229cf62bd3b8f65d23a2b132760e6bada458aa46eee134a313840c4`
