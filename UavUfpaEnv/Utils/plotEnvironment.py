import numpy as np
import pandas as pd
import geopandas as gpd
from shapely.geometry import Polygon, Point
import folium
import webbrowser
from IPython.display import display
import os

def plotEnvironment(endnodes, bus_route, boat_route, uavs=None, visible=False):
    
    # --- Step 1: Load your coordinates from the CSV file ---
    # Make sure the column names match your file.
    coord_Path = os.path.join(os.path.dirname(__file__), 'files', 'coord_ufpa.csv')
    df = pd.read_csv(coord_Path, delimiter=";")
    # print(df)

    # --- Step 2: Create a geometric object (a Polygon) ---
    # This creates a list of (longitude, latitude) tuples from your columns.
    polygon_geometry = Polygon(zip(df['longitude'], df['latitude']))

    # --- Step 3: Create a GeoDataFrame ---
    # A GeoDataFrame is like a regular DataFrame but with a special 'geometry' column.
    # CRS='EPSG:4326' tells GeoPandas your coordinates are in longitude/latitude format.
    gdf = gpd.GeoDataFrame(index=[0], crs='EPSG:4326', geometry=[polygon_geometry])

    # --- Step 4: Plot the data on an interactive map ---
    m = gdf.explore(
        color="red",          # Color of the perimeter line
        style_kwds={'fillOpacity': 0, 'weight': 3} # Style the fill and line thickness
    )

    # Add bus route to the map
    folium.PolyLine(
        locations=list(zip(bus_route['latitude'], bus_route['longitude'])),
        color='blue',
        weight=5,
        opacity=0.8,
        tooltip='Bus Route'
    ).add_to(m)

    # Add boat route to the map
    folium.PolyLine(
        locations=list(zip(boat_route['latitude'], boat_route['longitude'])),
        color='green',
        weight=5,
        opacity=0.8,
        tooltip='Boat Route'
    ).add_to(m)

    for name, data in endnodes.items():
        # print(f'Plotting endnode {name} at position {data["pos"]}')
        point = Point(data['pos'][1], data['pos'][0])
        point_gdf = gpd.GeoDataFrame(
            index=[0],
            crs='EPSG:4326',
            geometry=[point]
        )

        point_gdf.explore(
            m=m,                      # This adds the point to the same map 'm'
            color="blue",             # Set the color for the point
            marker_kwds={'radius': 8},# Make the marker a bit larger
            name=name       # Name for layer control
        )

    if uavs is not None:
        for i, uav in enumerate(uavs):
            point = Point(uav.longitude, uav.latitude)
            point_gdf = gpd.GeoDataFrame(
                index=[0],
                crs='EPSG:4326',
                geometry=[point]
            )

            point_gdf.explore(
                m=m,
                color="purple",
                marker_kwds={'radius': 5},
                name=f"UAV {i+1}"
            )

    folium.LayerControl().add_to(m)

    m.save("my_region_map.html")
    if visible:
        webbrowser.open("my_region_map.html")
    # display(m)