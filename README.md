# Programming I – Final Project: Airbnb Market Evolution in Barcelona

## Group members

| Full name | GitHub username |
|---|---|
| Mary Carmen Rubio Nicolás | maryrubionicolas |
| Berta Manchon | bertamanchon |
| Marina Rosendo Campoy | marinarosendo |
| Berta Puig | bertapuig |


## Part 1 – Algorithmic Simulation

We simulate an Airbnb-style market in a 10x10 city grid over 180 monthly steps.

We compare two versions of the simulation:

- V0: Original model without a limit on the number of properties per host.
- V1: Modified model with a maximum of two properties per host.

The results are saved in the reports folder:

- `graph1.png`: Final wealth distribution.
- `graph2_v0.png`: Evolution of active hosts under the original rule.
- `graph2_v1.png`: Comparison of the original and modified rules.

## Part 2 – Data-Driven Analysis

All data from December 2025 comes from Inside Airbnb (https://insideairbnb.com/get-the-data/). The March 2019 release is no longer publicly available on Inside Airbnb, so we use a public copy of the same release hosted by montera34. 

| Release | Save as | Link |
|---|---|---|
| March 2019 | `barcelona_2019.csv` | https://github.com/montera34/airbnb.barcelona/raw/refs/heads/master/data/original/airbnb/190308/listings_summary_barcelona_insideairbnb.csv |
| December 2025 | `listings.csv_1225.gz` | https://data.insideairbnb.com/spain/catalonia/barcelona/2025-12-14/data/listings.csv.gz |
| March 2026 | `listings.csv_0326.gz` | https://data.insideairbnb.com/spain/catalonia/barcelona/2026-03-21/data/listings.csv.gz |
| June 2026 | `listings.csv_0626.gz` | https://data.insideairbnb.com/spain/catalonia/barcelona/2026-06-24/data/listings.csv.gz |
| September 2026 | `listings.csv_0926.gz` | https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz |

The data files are not stored in the repository (see `.gitignore`).

### Part 2 summary

This analysis examines Airbnb market concentration in Barcelona between March 2019 and September 2026.

We analyse the share of listings managed by hosts with four or more listings, distinguishing between all listings, entire homes/apartments and private rooms.

The results are saved as `reports/graph3.png`.

