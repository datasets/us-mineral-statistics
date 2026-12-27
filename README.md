Year by year, how much of each mineral the United States mined or made, imported, exported, stockpiled and used, and what it cost, for 84 commodities from aluminum to zinc, most of them from 1900. The US Geological Survey compiled these tables from its own surveys and the Bureau of Mines before it. Over more than a century, and after inflation, many metals got much cheaper, among them aluminum, nickel and cobalt, while gold and platinum-group metals cost nearly three times as much.

## What stands out

- **Aluminum got 90% cheaper.** In 1998 dollars, a ton of aluminum cost about $14,000 in 1900–1904 and about $1,500 in 2017–2021, as electrolytic smelting scaled up.
- **Copper a third cheaper, zinc about the same.** Copper fell from about $5,800 a ton in 1900–1904 to $3,900 in 2016–2020 in real terms; zinc was about $2,000 in both 1900–1904 and 2018–2022.
- **Gold and platinum-group metals nearly three times dearer.** Gold rose from about $11 million a ton (in 1998 dollars) in 1900–1904 to $32 million in 2018–2022; platinum-group metals (USGS's unit value for platinum, palladium and the rest together) from $11 million to $29 million, with 2022 the highest in the series.
- **Lithium, cheaper.** Its unit value in 1998 dollars was about $33,000 a ton in 1936, the first year with a price, and averaged about $4,200 in 2017–2021.

## Data

- `data/mineral-prices.csv`: the USGS unit value per metric ton, in dollars of the day and in constant 1998 dollars, for each commodity and year. Start here for prices. USGS prints a price of 0 for gemstones in 1922–1928, when it had no quantities or values; those seven years are left out of this file.
- `data/mineral-statistics.csv`: every value in the USGS data tables in long format, one row per commodity, year and measure: production, imports, exports, stocks, consumption, world production, unit values and, for some commodities, extras such as employment or net import reliance. Each row has its unit. Where USGS gives a code instead of a number, `flag` has it (W: withheld to protect company data; E: exporter, in aluminum's net import reliance; (2): less than half a unit, in mercury exports; < 100,000: as printed, in zirconium production).
- `data/series.csv`: the 105 series across 84 commodities, the years each covers (from 1900, ending between 2017 and 2023), the quantity unit and the USGS workbook it came from.

Most quantities are in metric tons, either gross weight or content of the element (copper content, for example): check `unit`. A few commodities split into several series: clays (ball clay, bentonite, kaolin and others), manufactured abrasives, bauxite and alumina, iron and steel (pig iron, direct reduced iron, steel), mica, nickel, and titanium metal and minerals.

## Method

- **Unit value** is USGS's yearly measure of the price of a ton in the US market. Depending on the commodity and period it comes from a published price series, a weighted mix of prices, or the value of trade or production divided by its quantity, and the basis can change over time (lithium, for example, uses a lithium carbonate price before 2001 and import values after); each workbook's notes say which. USGS converts it to 1998 dollars with the Consumer Price Index for All Urban Consumers (CPI-U).
- **Apparent consumption** is production plus imports minus exports, adjusted for changes in stocks.
- **Build.** `scripts/build.py` reads the table on each sheet from the "Year" header row down to the footnotes, cleans the column headings (spacing and footnote marks) and keeps every value. Titanium minerals have two header rows (for example Imports, then Ilmenite, Slag and Total); those measures are named "Imports - Ilmenite" and so on, and their prices stay in the long table only. Two workbooks repeat a year with different numbers (cadmium 2021, nickel 2019); we cannot tell which row is which year, so both rows are left out. Commodity names follow the USGS index page.
- **Units are each sheet's stated unit.** USGS's notes, embedded in each workbook as a Word document, record exceptions for some years that the tables do not mark: for example boron world production in 1964–1975 is B2O3 content, cesium imports in 1963–1988 and tellurium imports to 1974 and exports are gross weight, arsenic exports from 2002 are gross metal weight, and strontium world production from 1951 is celestite and may be gross weight. Read the workbook notes (in `archive/xlsx/`) before comparing trade or world quantities across years.
- USGS's page also has older workbooks for industrial quartz crystal and thallium, which are not included here.
- The workbooks were updated at different times, so the last year differs by commodity (2017 for cesium, 2023 for wollastonite, mostly 2020–2022).

## Source and licence

U.S. Geological Survey, [Historical Statistics for Mineral and Material Commodities in the United States](https://www.usgs.gov/centers/national-minerals-information-center/historical-statistics-mineral-and-material-commodities) (Data Series 140; Kelly, T.D., and Matos, G.R., comps., [doi:10.3133/ds140](https://doi.org/10.3133/ds140)), the 84 supply-demand workbooks, retrieved 12 December 2026. The workbooks are in `archive/xlsx/` and their URLs in `archive/xlsx-urls.txt`; checksums in `archive/PROVENANCE.md`.

Licence: public domain. USGS-authored or produced data and information are in the US public domain (USGS copyrights and credits policy). Please credit the U.S. Geological Survey.

This is a frozen snapshot. USGS revises the workbooks every year or two; the current figures are on the USGS page.
