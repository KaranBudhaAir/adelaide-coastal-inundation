\## LAS dataset coordinate system issue (Day 3)

\- Issue: Create LAS Dataset initially run with no coordinate system set. Map rendered

&#x20; the layer over France instead of Adelaide ("Unknown Coordinate System" warning).

\- Cause: raw lidar X/Y values (plain MGA Zone 54 eastings/northings) had no CRS

&#x20; metadata attached, so the basemap misinterpreted them.

\- Fix: deleted the .lasd, recreated via Create LAS Dataset with Coordinate System

&#x20; explicitly set to Projected Coordinate System > Australia and New Zealand >

&#x20; GDA 1994 > MGA Zone 54 (GDA\_1994\_MGA\_Zone\_54). Confirmed correct render via

&#x20; Zoom To Layer (West Lakes shore).

\- Also computed statistics + enabled Store Relative Paths for portability.



\## Classification QA (Day 3)

\- Ground (class 2): 43.48% of points, \~3.3 pts/m\\u00b2 \\u2014 sufficient for 1m DEM.

\- Unclassified (class 1): 56.47% \\u2014 vendor did not run full classification.

\- No building (class 6) or vegetation (class 3\\u20135) codes present anywhere in the

&#x20; 4 tiles \\u2014 confirmed by absence from LAS Dataset Statistics report (tool reports

&#x20; even negligible categories, e.g. Water at 155 points, so true absence = zero).

\- Decision: building/vegetation footprints to be sourced from open data, not LAS

&#x20; classification.







\# Problem Log — Adelaide Coastal Inundation Project



\## Day 5 — Clip/Select By Location returned 0 features



\*\*Issue:\*\* Attempting to clip survey marks to the AOI using the Clip

tool (and separately, Select By Location) returned 0 features, despite

the survey marks and AOI boundary sharing the same CRS.



\*\*Investigation:\*\* Used Calculate Geometry Attributes to add geom\_x/

geom\_y fields to the survey marks layer, confirming their true

coordinates genuinely fell within the AOI bounds — ruling out a CRS

mismatch or genuinely sparse data. Root cause was narrowed to a likely

geometry issue with the AOI boundary polygon itself (possibly a

points-vs-polygon artifact from how it was originally generated via

Create Fishnet), but was not conclusively confirmed.



\*\*Workaround:\*\* Since the AOI is a perfect rectangle, filtered survey

marks using Select By Attributes on easting/northing fields against

the AOI's known min/max bounds — mathematically equivalent to a true

spatial clip for a rectangular boundary. Returned 294 marks within the

AOI, used for subsequent DEM QA (see data\_register.csv).



\*\*Status:\*\* Resolved via workaround. Root cause not fully confirmed;

not pursued further as it did not block project progress.



\## Day 6 — Inverted/incorrect flood raster gave impossible result



\*\*Issue:\*\* When building the +1.0m flood scenario, the initial

Buildings\_Affected\_1m result showed only 3 buildings affected — fewer

than the +0.5m scenario's 10 buildings. This is logically impossible,

since +1.0m is a cumulative threshold that must include everything

flooded at +0.5m, plus additional area.



\*\*Investigation:\*\* Compared total flooded area between the two

rasters — +1.0m's area was barely larger than +0.5m's, which should

not be the case for a genuinely cumulative condition. Suspected the

Raster Calculator expression used to build the +1.0m raster was

incorrect (e.g. an inverted or non-cumulative condition).



\*\*Fix:\*\* Rebuilt the +1.0m raster from scratch using the explicit

expression "DEM\_1m"<=1.0, confirmed the new Value=1 cell count

(462,209 cells) was correctly larger than the +0.5m count (439,665

cells), then re-ran the full Raster to Polygon → Select By Location

workflow. Corrected building count: 27 (consistent with expected

monotonic increase across scenarios).



\*\*Status:\*\* Resolved. Serves as a useful sanity-check lesson: always

verify that cumulative scenario results increase monotonically before

trusting a derived count.

