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

