
import pandas as pd
import numpy as np

def count_towers_proximity():
    print("Loading dataset...")
    # 240.csv has no header. Index 1=MCC, 2=MNC, 6=Lon, 7=Lat
    df = pd.read_csv('code/240.csv', header=None)
    
    # Filter for Telia (MCC 240, MNC 01)
    telia = df[(df[1] == 240) & (df[2] == 1)].copy()
    telia.rename(columns={6: 'lon', 7: 'lat'}, inplace=True)
    
    print(f"Total Telia Cells Found Total: {len(telia)}")
    
    # Define Regions (From User Step 197)
    areas = {
        "Urban (Västerås)": {
            "lat_min": 59.574324, "lat_max": 59.660062, 
            "lon_min": 16.452049, "lon_max": 16.639471
        },
        "Suburban (Skåne)": {
            "lat_min": 55.335833, "lat_max": 56.463164, 
            "lon_min": 12.807758, "lon_max": 14.403904
        },
        "Rural (North)": {
            "lat_min": 63.352256, "lat_max": 64.496721, 
            "lon_min": 16.819951, "lon_max": 18.737000
        }
    }
    
    EPSILON = 0.0002

    for name, bounds in areas.items():
        # Filter Region
        region_data = telia[
            (telia['lat'].between(bounds['lat_min'], bounds['lat_max'])) & 
            (telia['lon'].between(bounds['lon_min'], bounds['lon_max']))
        ]
        
        points = region_data[['lat', 'lon']].values
        total_cells = len(points)
        
        if total_cells == 0:
            print(f"\n--- {name} ---")
            print("No cells found.")
            continue
            
        # Clustering Logic
        grid = {}
        total_towers = 0
        
        for lat, lon in points:
            found_cluster = False
            gx = int(lat / EPSILON)
            gy = int(lon / EPSILON)
            
            search_range = [-1, 0, 1]
            for dx in search_range:
                for dy in search_range:
                    key = (gx + dx, gy + dy)
                    if key in grid:
                        for t_lat, t_lon in grid[key]:
                            if abs(lat - t_lat) < EPSILON and abs(lon - t_lon) < EPSILON:
                                found_cluster = True
                                break
                    if found_cluster: break
                if found_cluster: break
                
            if not found_cluster:
                total_towers += 1
                key = (gx, gy)
                if key not in grid:
                    grid[key] = []
                grid[key].append((lat, lon))
        
        ratio = total_cells / total_towers if total_towers > 0 else 0
        
        print(f"\n--- {name} ---")
        print(f"Total Cells: {total_cells}")
        print(f"Unique Towers (Sites): {total_towers}")
        print(f"Ratio (Cells/Tower): {ratio:.2f}")

if __name__ == "__main__":
    count_towers_proximity()
