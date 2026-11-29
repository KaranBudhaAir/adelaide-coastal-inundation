# Scope document

\# Scope document



Date: 2026-11-30



\## 1. Client question

A coastal council wants to know which buildings and roads between Semaphore and

West Beach would be flooded by the sea if water levels rose 0.5 m, 1.0 m and

1.5 m above the local high tide. It also wants to know how reliable the

elevation data behind that answer is, and how the shoreline has changed recently.



\## 2. Study area

Semaphore to West Beach, Adelaide, South Australia. The first processing pass

may use a shorter section of this coast, to keep the lidar data manageable.

The section chosen will be recorded in the data register.



\## 3. In scope

\- Lidar to DEM, CRS fixed to GDA2020 / MGA54, heights in AHD

\- QA of vertical accuracy against SA Government survey marks (ICSM guidance)

\- Connected flooding at +0.5 m, +1.0 m, +1.5 m above local high tide

\- Buildings and road length affected per scenario

\- Web map and a short client-style report



\## 4. Out of scope

\- Storm surge, wave setup, groundwater, erosion, stormwater drainage

\- Hydrodynamic modelling

\- Cadastral or engineering survey



\## 5. Deliverables

\- Data register and problem log

\- DEM from lidar, in GDA2020 / MGA54 with AHD heights

\- QA report: coverage, point density, CRS check, vertical accuracy at 95%

&#x20; confidence against survey marks, with an ICSM pass or fail

\- Flood extents for the three scenarios, with building counts and road length affected

\- Automated pipeline with the water level as a parameter

\- Web map published to ArcGIS Online

\- Client-style technical report (2 to 3 pages, PDF)

\- GitHub repository with README

\- Packaged archive with metadata

\- If time allows: land-cover classification and shoreline change from Sentinel-2



\## 6. Assumptions

\- The flood model is a connected "bathtub" model: land below the water level

&#x20; that is connected to the sea is flooded. It is a screening tool, not a forecast.

\- The scenarios (+0.5, +1.0, +1.5 m) are illustrative sea-level rises, not predictions.

\- The local high-tide reference comes from the Bureau of Meteorology (for example

&#x20; Outer Harbor) and will be recorded in m AHD with its source.

\- Lidar is treated as the best available ground model, and its accuracy is

&#x20; checked against survey marks on hard, open ground.

\- Building and road data come from open government sources. Their date and

&#x20; completeness will be recorded in the data register.

\- The lidar survey year may be older than current conditions, especially on

&#x20; beaches and dunes.

