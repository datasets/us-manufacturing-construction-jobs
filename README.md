Between January 2001 and April 2006, US factories lost 2.9 million jobs while construction added 900,000, most of them building and fitting out homes. When the housing bubble burst, construction shed 2.3 million jobs by January 2011 and factories lost 2.6 million more. Manufacturing has never regained its 1979 peak: it has 12.7 million payroll jobs today, against 19.6 million in June 1979.

This dataset gives US employment month by month from January 1939 to November 2026 in manufacturing, construction and two parts of residential construction, alongside all nonfarm payroll jobs, manufacturing's share of them, and the share of 25- to 54-year-olds in work. These national series illustrate the argument of Charles, Hurst and Notowidigdo (Journal of Economic Perspectives, 2016) that the housing boom masked the decline of factory work.

## What stands out

From January 2001 to April 2006, the month construction employment peaked before the housing bust, manufacturing fell from 17.1 million jobs to 14.2 million (down 2.9 million, or 17%). Over the same months construction rose from 6.8 million to 7.7 million (up 900,000), and residential building plus residential specialty trade contractors rose from 2.6 million to 3.45 million (up 850,000). The housing boom's new jobs equalled about three in ten of the factory jobs lost.

Then both fell together. From April 2006 to January 2011 construction lost 2.3 million jobs (down 30%) and manufacturing 2.6 million. The share of 25- to 54-year-olds in work fell from 79.6% to 75.2%.

Manufacturing's share of all payroll jobs fell from 30% in January 1939 and 22% in June 1979 to 8% in November 2026. Construction passed its 2006 level in May 2022 and stands at 8.4 million jobs.

## Data

`data/us-jobs-by-sector.csv`: one row per month, January 1939 to November 2026 (1,055 rows). Payroll employment counts are thousands of jobs; the share and rate columns are percentages. All are seasonally adjusted, as published on the retrieval date.

- `date`: the month, written as its first day (YYYY-MM-01).
- `total_nonfarm`: all employees on nonfarm payrolls (BLS series CES0000000001).
- `manufacturing`: all employees in manufacturing (CES3000000001).
- `construction`: all employees in construction (CES2000000001).
- `residential_building`: all employees in residential building construction (CES2023610001). From January 1985.
- `residential_specialty_trades`: all employees of residential specialty trade contractors, such as plumbers, electricians and roofers working on homes (CES2023800101). From January 2001.
- `manufacturing_share`: manufacturing as a percentage of all nonfarm payroll jobs, calculated for this dataset as 100 x manufacturing / total_nonfarm, rounded to 2 decimals.
- `employment_rate_25_54`: the employment-population ratio for people aged 25 to 54, in percent (Current Population Survey, LNS12300060). From January 1948. Empty for October 2025, when the survey was not run during the lapse in federal appropriations.

## Caveats

- Payroll figures count jobs, not people: someone with two jobs counts twice. The employment rate comes from a separate household survey and counts people.
- Construction employment includes non-residential and civil engineering work, so not all of the 2001-2006 rise was housing; the two residential series show the housing part directly.
- The masking argument in the paper is about who lost and found work (mostly men without a college degree, by local area); this dataset shows the national totals only.

## Source and licence

US Bureau of Labor Statistics, Current Employment Statistics (https://www.bls.gov/ces/) and Current Population Survey (https://data.bls.gov/timeseries/LNS12300060), retrieved on 2026-12-13 from FRED, Federal Reserve Bank of St. Louis (series PAYEMS, MANEMP, USCONS, CES2023610001, CES2023800101, LNS12300060; for example https://fred.stlouisfed.org/series/MANEMP).

Licence: public domain (US-PD). BLS says: "everything that we publish, both in hard copy and electronically, is in the public domain, except for previously copyrighted photographs and illustrations. You are free to use our public domain material without specific permission, although we do ask that you cite the Bureau of Labor Statistics as the source." (https://www.bls.gov/opub/copyright-information.htm). Source: US Bureau of Labor Statistics.

Background: Kerwin Kofi Charles, Erik Hurst and Matthew J. Notowidigdo, "The Masking of the Decline in Manufacturing Employment by the Housing Bubble", Journal of Economic Perspectives 30(2), Spring 2016, https://www.aeaweb.org/articles?id=10.1257/jep.30.2.179.

## Cite as

US Bureau of Labor Statistics, Current Employment Statistics and Current Population Survey, retrieved from FRED on 2026-12-13. Packaged as "US factory and construction jobs since 1939", DataHub, https://datahub.io/core/us-manufacturing-construction-jobs.

## Upkeep

This is a frozen snapshot taken on 2026-12-13, with data to November 2026; it is not updated. `scripts/fetch.sh` downloads the six FRED series into `archive/` and `scripts/build.py` rebuilds the CSV from them.
