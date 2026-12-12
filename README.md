Every year since 1900, how much of each mineral the United States mined or made, imported, exported, stockpiled and used, and what it cost, for 84 commodities from aluminum to zinc. The US Geological Survey compiled these tables from its own surveys and the Bureau of Mines before it. They show a century of falling prices for the metals that industry learned to make cheaply, and rising prices for the rare ones.

## What stands out

- **Aluminum got 90% cheaper.** In 1998 dollars, a ton of aluminum cost about $14,000 in 1900–1904 and about $1,500 in 2017–2021, as electrolytic smelting scaled up.
- **Copper a third cheaper, zinc about the same.** Copper fell from about $5,800 a ton to $3,900 in real terms; zinc was about $2,000 at both ends.
- **Gold and platinum nearly three times dearer.** Gold rose from about $11 million a ton (in 1998 dollars) in 1900–1904 to $32 million in 2018–2022; platinum-group metals from $11 million to $29 million, with the 2022 price the highest in the series.
- **Lithium, cheaper.** Its unit value in 1998 dollars fell from about $33,000 a ton in the late 1930s to about $4,200 in 2017–2021.

## Data

- `data/mineral-prices.csv`: the USGS unit value per metric ton, in dollars of the day and in constant 1998 dollars, for each commodity and year. Start here for prices.
- `data/mineral-statistics.csv`: every number in the USGS tables in long format, one row per commodity, year and measure: production, imports, exports, stocks, consumption, world production, unit values and, for some commodities, extras such as employment or net import reliance. Each row has its unit. Where USGS gives a code instead of a number, `flag` has it (W: withheld to protect company data; E: estimated).
- `data/series.csv`: the 105 series across 84 commodities, the years each covers (from 1900, ending between 2017 and 2023), the quantity unit and the USGS workbook it came from.

Most quantities are in metric tons, either gross weight or content of the element (copper content, for example): check `unit`. A few commodities split into several series: clays (ball clay, bentonite, kaolin and others), manufactured abrasives, bauxite and alumina, iron and steel (pig iron, direct reduced iron, steel), mica, nickel, and titanium metal and minerals.

## Method

- **Unit value** is USGS's measure of the average price in the US market, usually the value of US consumption or production divided by its quantity; the 1998-dollar value is deflated with the Consumer Price Index by USGS. It is a yearly average, not a market quote.
- **Apparent consumption** is production plus imports minus exports, adjusted for changes in stocks.
- **Build.** `scripts/build.py` reads the first table of each workbook (every sheet for multi-series workbooks) from the "Year" header row down to the footnotes, cleans the column headings (spacing and footnote marks) and keeps every value. Two workbooks repeat a year (cadmium 2021, nickel 2019); we keep the first row for that year. Commodity names follow the USGS index page.
- The workbooks were updated at different times, so the last year differs by commodity (2017 for cesium, 2023 for wollastonite, mostly 2020–2022).

## Source and licence

U.S. Geological Survey, [Historical Statistics for Mineral and Material Commodities in the United States](https://www.usgs.gov/centers/national-minerals-information-center/historical-statistics-mineral-and-material-commodities) (Data Series 140; Kelly, T.D., and Matos, G.R., comps., [doi:10.3133/ds140](https://doi.org/10.3133/ds140)), the 84 supply-demand workbooks, retrieved 12 December 2026. The workbooks are in `archive/xlsx/` and their URLs in `archive/xlsx-urls.txt`; checksums in `archive/PROVENANCE.md`.

Licence: public domain. USGS information is a work of the US federal government and is not subject to copyright in the United States. Please credit the U.S. Geological Survey.

This is a frozen snapshot. USGS revises the workbooks every year or two; the current figures are on the USGS page.
