import pandas as pd
import random
import os

# Backend folder chya aat datasets folder cha path set karne
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "datasets")

# Folder nasel tar create karne
if not os.path.exists(DATASET_DIR):
    os.makedirs(DATASET_DIR)

def generate_dataset(sector, rows=500):
    data = []
    for _ in range(rows):
        record = {
            "Src IP": f"192.168.1.{random.randint(1,254)}",
            "Dst IP": f"10.0.0.{random.randint(1,254)}", # Dst IP thoda vegla thevla
            "Src Port": random.randint(1024, 65535),
            "Dst Port": random.choice([21, 22, 53, 80, 443, 3389]), # Common ports
            "Protocol": random.choice(["TCP", "UDP", "ICMP"]),
            "Flags": random.choice(["SYN", "ACK", "FIN", "URG", "PSH", "FIN+URG"]),
            "Timestamp": pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S') # Time add kela
        }
        data.append(record)

    df = pd.DataFrame(data)
    file_path = os.path.join(DATASET_DIR, f"{sector}.csv")
    df.to_csv(file_path, index=False)
    return file_path # Path return kela mhanje app.py la vaparta yeil

if __name__ == "__main__":
    sectors = ["banking", "cloud", "cybercrime", "government", "it_company", "isp"]
    for s in sectors:
        generate_dataset(s)