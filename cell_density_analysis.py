
import pandas as pd
import numpy as np

def calculate_density():
    # 1. Load Data
    headers = ['radio', 'mcc', 'mnc', 'lac', 'cid', 'psc', 'lon', 'lat', 'range', 'samples', 'changeable', 'created', 'updated', 'avg_signal']
    print("Loading dataset...")
    df = pd.read_csv('code/240.csv', header=None, names=headers)
    
    # 2. Filter for Telia (240 01)
    # Note: Sometimes Telia is 240 01, but OpenCelliD might use others. We stick to user's instruction (240 01)
    print("Filtering for Telia (MNC 01)...")
    telia = df[(df['mcc'] == 240) & (df['mnc'] == 1)]
    
    # 3. Define Representative Areas
    # Västerås (Urban Proxy)
    # Center approx: 59.61, 16.55. Box ~5x5 km? User said "Västerås tätort" area 52 km2. 
    # sqrt(52) = 7.2 km side.
    # Lat: 59.58 to 59.64. Lon: 16.48 to 16.62 (~7-8km width)
    
    # Skåne (Suburban Proxy)
    # User said Skåne Län ~11000 km2. That's huge. 
    # Let's verify if we use the whole box 55.3-56.5 Lat, 12.4-14.5 Lon, we might include sea.
    # OpenCelliD data is land-based. We can use a large box in Skåne, e.g. covering Malmö-Lund-Helsingborg corridor?
    # Or just a large chunk. Let's try to capture specific populated areas or just the whole range approx.
    # Better: A mix of towns and fields in Skåne.
    # Let's use a box around Middle Skåne (Höör/Eslöv) or just everything in lat range.
    # Let's use bounding box for the whole Skåne roughly (55.4 - 56.5, 12.5 - 14.5).
    
    # Rural (North)
    # Västerbotten Interior (Same as before)
    
    areas = {
        "Urban (Västerås)": {
            # North East: 59.660062, 16.639471
            # South West: 59.574324, 16.452049
            "lat_min": 59.574324, "lat_max": 59.660062, 
            "lon_min": 16.452049, "lon_max": 16.639471,
            "manual_area": 52.34
        },
        "Suburban Area (Skåne Sample)": {
            # North East: 56.463164, 14.403904
            # South West: 55.335833, 12.807758
            "lat_min": 55.335833, "lat_max": 56.463164, 
            "lon_min": 12.807758, "lon_max": 14.403904,
            "manual_area": 11000
        },
        "Rural (Northern Sweden)": {
            # North East: 64.496721, 18.737000
            # South West: 63.352256, 16.819951
            "lat_min": 63.352256, "lat_max": 64.496721, 
            "lon_min": 16.819951, "lon_max": 18.737000,
            "manual_area": None
        }
    }
    
    results = []
    
    for name, bounds in areas.items():
        # Filter cells in box
        mask = (telia['lat'].between(bounds['lat_min'], bounds['lat_max'])) & \
               (telia['lon'].between(bounds['lon_min'], bounds['lon_max']))
        cells = telia[mask]
        
        # Estimate unique sites (Sector grouping)
        unique_sites = len(cells.groupby([cells['lat'].round(3), cells['lon'].round(3)]))
        
        # Determine Area Size
        if bounds['manual_area']:
            area_km2 = bounds['manual_area']
        else:
            # Calculate Area Size dynamically
            lat_dist = (bounds['lat_max'] - bounds['lat_min']) * 111.32
            avg_lat_rad = np.radians((bounds['lat_min'] + bounds['lat_max']) / 2)
            lon_dist = (bounds['lon_max'] - bounds['lon_min']) * 111.32 * np.cos(avg_lat_rad)
            area_km2 = lat_dist * lon_dist
        
        if area_km2 > 0:
            site_density = unique_sites / area_km2
        else:
            site_density = 0
            
        results.append({
            "Area": name,
            "Physical Sites": unique_sites,
            "Area (km2)": round(area_km2, 1),
            "Site Density (sites/km2)": round(site_density, 3)
        })
        
    # Output Results
    print("\n--- UPDATED DENSITY ANALYSIS (Västerås/Skåne/North) ---")
    results_df = pd.DataFrame(results)
    print(results_df.to_string(index=False))
    
    # Save
    results_df.to_csv('code/density_results_v2.csv', index=False)

if __name__ == "__main__":
    calculate_density()
