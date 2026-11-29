# Adelaide Coastal Inundation & Change Mapping

Study area: Semaphore to West Beach, Adelaide, South Australia.
Author: Karan Budha Air
Created: 2026-11-29

## Client question
Which people, buildings and roads between Semaphore and West Beach are exposed to
sea-level scenarios of +0.5 m, +1.0 m and +1.5 m above local high tide, and how
reliable is the elevation data behind that answer?

## Key settings
- Horizontal CRS: GDA2020 / MGA Zone 54 (EPSG:7854)
- Vertical datum: AHD
- Flood method: connected flooding (areas below the water level AND connected to the sea)

## Limitations (stated up front)
Connected "bathtub" model only. No storm surge, wave setup, groundwater, erosion or
hydrodynamic modelling.

## Folder guide
- 01_Data: raw and processed data (not stored in Git)
- 02_Processing: ArcGIS Pro project and scratch space
- 03_QA: QA scripts, check point results, QA report
- 04_Outputs: maps, web map links, client report
- 05_Archive: final packaged delivery with metadata
- docs: scope, data register, problem log
- scripts: Python code (survey line planning, QA, pipeline)

## Status
Day 1 setup complete. See docs/problem_log.md for problems solved along the way.
