
import pandas as pd

def count_sites():
    headers = ['radio', 'mcc', 'mnc', 'lac', 'cid', 'psc', 'lon', 'lat', 'range', 'samples', 'changeable', 'created', 'updated', 'avg_signal']
    print("Loading dataset...")
    df = pd.read_csv('code/240.csv', header=None, names=headers)
    
    # Filter for Telia (240 01)
    telia = df[(df['mcc'] == 240) & (df['mnc'] == 1)]
    
    total_cells = len(telia)
    
    # Estimate Sites by unique location (rounding to 4 decimal places approx 11m, identifying collocated sectors)
    unique_sites = telia.groupby([telia['lat'].round(4), telia['lon'].round(4)]).size().reset_index()
    total_sites = len(unique_sites)
    
    print(f"\n--- TELIA NETWORK STATISTICS (OpenCelliD) ---")
    print(f"Total Cells (Sectors/Antennas): {total_cells}")
    print(f"Estimated Physical Sites (Unique Locations): {total_sites}")
    print(f"Average Cells per Site: {total_cells/total_sites:.2f}")

if __name__ == "__main__":
    count_sites()
