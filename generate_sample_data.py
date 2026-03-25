from pathlib import Path
import pandas as pd
import numpy as np

from common.config import RAW_DIR
from common.io_utils import ensure_dir


def main():
    ensure_dir(RAW_DIR)
    rows = []
    base_time = 1118936700200
    frame_count = 120

    for frame in range(1, frame_count + 1):
        global_time = base_time + frame * 100
        for vehicle_id, lane_id, x_base, y_start, speed, acc in [
            (101, 2, 10.0, 100.0, 15.0, 0.0),
            (102, 2, 10.2, 120.0, 13.5, -3.4 if 50 <= frame <= 55 else 0.0),
            (103, 3 if frame > 60 else 2, 12.5, 140.0, 14.0, 0.0),
            (104, 3, 20.0, 160.0, 18.0, 0.0),
        ]:
            rows.append({
                "Vehicle_ID": vehicle_id,
                "Frame_ID": frame,
                "Total_Frames": frame_count,
                "Global_Time": global_time,
                "Local_X": x_base + np.random.normal(0, 0.1),
                "Local_Y": y_start + speed * frame * 0.1,
                "Global_X": x_base + 1000,
                "Global_Y": y_start + 2000,
                "v_length": 15.0,
                "v_Width": 6.0,
                "v_Class": 2,
                "v_Vel": speed,
                "v_Acc": acc,
                "Lane_ID": lane_id,
                "O_Zone": 0,
                "D_Zone": 0,
                "Int_ID": 0,
                "Section_ID": 1,
                "Direction": 1,
                "Movement": 1,
                "Preceding": 0,
                "Following": 0,
                "Space_Headway": 10.0,
                "Time_Headway": 1.0,
                "Location": "US-101",
            })

    df = pd.DataFrame(rows)
    output_path = Path(RAW_DIR) / "sample_us101_input.csv"
    df.to_csv(output_path, index=False)
    print(f"Sample data written to {output_path}")


if __name__ == "__main__":
    main()
