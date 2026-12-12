# Fact check: us-mineral-statistics

```sh
pip install openpyxl && python3 scripts/build.py
grep -E '^Aluminum,Aluminum,(190[0-4]|201[7-9]|202[01]),' data/mineral-prices.csv   # 1998$: ~14,000 then ~1,500
grep -E '^Gold,Gold,(190[0-4]|201[89]|202[0-2]),' data/mineral-prices.csv
```
