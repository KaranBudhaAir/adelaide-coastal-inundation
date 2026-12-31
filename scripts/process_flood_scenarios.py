"""
process_flood_scenarios.py

Automates the Adelaide Coastal Inundation flood impact analysis:
for each sea level rise scenario, thresholds the DEM, converts the
flooded area to polygons, and intersects it against building and
road network layers to count affected features.

Author: Karan Budha Air
Project: Adelaide Coastal Inundation & Change Mapping
"""

import arcpy

def clear_old_layers():
    """Removes any existing map layers that this script is about to recreate,
    so overwriting them doesn't leave broken/orphaned layers in the Contents pane."""
    aprx = arcpy.mp.ArcGISProject("CURRENT")
    active_map = aprx.activeMap
    if not active_map:
        return

    names_to_clear = ["Buildings_Affected_All", "Roads_Affected_All"]
    for threshold, name_label in SCENARIOS:
        names_to_clear.extend([
            f"Flood_{name_label}",
            f"Flood_{name_label}_Polygon",
            f"Flood_{name_label}_Extent",
            f"Buildings_Affected_{name_label}",
            f"Roads_Affected_{name_label}",
        ])

    for lyr in list(active_map.listLayers()):
        if lyr.name in names_to_clear:
            active_map.removeLayer(lyr)

# -----------------------------------------------------------------
# Configuration - adjust these if reusing this script on new data
# -----------------------------------------------------------------
WORKSPACE = arcpy.GetParameterAsText(0)
DEM_NAME = "DEM_1m"
BUILDINGS_LAYER = "Buildings_Polygon"
ROADS_LAYER = "Roads_GDA94"

# Each tuple: (threshold in meters, naming label used in output names)
SCENARIOS = [
    (0.5, "0_5"),
    (1.0, "1"),
    (1.5, "1_5"),
]


def process_scenario(threshold, name_label):
    """
    Runs the full flood impact workflow for one sea level rise scenario.
    Returns the names of the buildings and roads output datasets.
    """
    dem = arcpy.Raster(DEM_NAME)
    flood_raster = dem <= threshold
    flood_raster.save(f"Flood_{name_label}")

    arcpy.conversion.RasterToPolygon(
        f"Flood_{name_label}", f"Flood_{name_label}_Polygon", "NO_SIMPLIFY", "Value"
    )
    arcpy.analysis.Select(
        f"Flood_{name_label}_Polygon", f"Flood_{name_label}_Extent", "gridcode = 1"
    )

    arcpy.management.MakeFeatureLayer(BUILDINGS_LAYER, "buildings_lyr")
    arcpy.management.SelectLayerByLocation("buildings_lyr", "INTERSECT", f"Flood_{name_label}_Extent")
    buildings_out = f"Buildings_Affected_{name_label}"
    arcpy.conversion.ExportFeatures("buildings_lyr", buildings_out)
    arcpy.management.AddField(buildings_out, "scenario", "TEXT")
    arcpy.management.CalculateField(buildings_out, "scenario", f'"{name_label}"')

    arcpy.management.MakeFeatureLayer(ROADS_LAYER, "roads_lyr")
    arcpy.management.SelectLayerByLocation("roads_lyr", "INTERSECT", f"Flood_{name_label}_Extent")
    roads_out = f"Roads_Affected_{name_label}"
    arcpy.conversion.ExportFeatures("roads_lyr", roads_out)
    arcpy.management.AddField(roads_out, "scenario", "TEXT")
    arcpy.management.CalculateField(roads_out, "scenario", f'"{name_label}"')

    b_count = arcpy.management.GetCount(buildings_out)
    r_count = arcpy.management.GetCount(roads_out)
    arcpy.AddMessage(f"Scenario {name_label}: {b_count} buildings affected, {r_count} roads affected")

    return buildings_out, roads_out


def main():
    arcpy.env.workspace = WORKSPACE
    arcpy.env.overwriteOutput = True

    buildings_outputs = []
    roads_outputs = []

    for threshold, name_label in SCENARIOS:
        b_out, r_out = process_scenario(threshold, name_label)
        buildings_outputs.append(b_out)
        roads_outputs.append(r_out)

    arcpy.management.Merge(buildings_outputs, "Buildings_Affected_All")
    arcpy.management.Merge(roads_outputs, "Roads_Affected_All")
    arcpy.AddMessage("Done. Combined results: Buildings_Affected_All, Roads_Affected_All")


if __name__ == "__main__":
    main()
