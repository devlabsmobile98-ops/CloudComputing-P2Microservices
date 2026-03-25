import os
import pandas as pd


def save_event_windows(df: pd.DataFrame, events, output_dir="output", max_per_type=50):
    summary_rows = []

    if not events:
        summary_df = pd.DataFrame(summary_rows)
        summary_df.to_csv(os.path.join(output_dir, "windows_summary.csv"), index=False)
        return summary_df

    for scenario_type in sorted(set(e["scenario_type"] for e in events)):
        scenario_events = [e for e in events if e["scenario_type"] == scenario_type][:max_per_type]
        scenario_dir = os.path.join(output_dir, scenario_type)
        os.makedirs(scenario_dir, exist_ok=True)

        for event in scenario_events:
            vehicle_id = event["vehicle_id"]
            mid_frame = event["mid_frame"]
            start_frame = mid_frame - 25
            end_frame = mid_frame + 24

            ego_rows = df[
                (df["Vehicle_ID"] == vehicle_id)
                & (df["Frame_ID"] >= start_frame)
                & (df["Frame_ID"] <= end_frame)
            ].copy()

            if ego_rows.empty:
                continue

            frame_ids = ego_rows["Frame_ID"].unique().tolist()
            ego_local_y_map = ego_rows.set_index("Frame_ID")["Local_Y"].to_dict()

            scenario_window = df[df["Frame_ID"].isin(frame_ids)].copy()
            scenario_window["ego_Local_Y"] = scenario_window["Frame_ID"].map(ego_local_y_map)
            scenario_window["distance_from_ego_y"] = scenario_window["Local_Y"] - scenario_window["ego_Local_Y"]
            scenario_window = scenario_window[scenario_window["distance_from_ego_y"].abs() <= 70].copy()
            scenario_window["is_ego"] = scenario_window["Vehicle_ID"] == vehicle_id
            scenario_window["scenario_label"] = scenario_type

            filename = f"{scenario_type}_veh{vehicle_id}_mid{mid_frame}.csv"
            filepath = os.path.join(scenario_dir, filename)
            scenario_window.to_csv(filepath, index=False)

            summary_rows.append({
                "scenario": scenario_type,
                "vehicle_id": vehicle_id,
                "mid_frame": mid_frame,
                "start_frame": start_frame,
                "end_frame": end_frame,
                "rows_saved": len(scenario_window),
                "unique_vehicles": scenario_window["Vehicle_ID"].nunique(),
                "file": filepath,
            })

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(os.path.join(output_dir, "windows_summary.csv"), index=False)
    return summary_df
