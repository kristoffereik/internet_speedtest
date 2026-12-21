import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from plotly.colors import qualitative
from plotly.subplots import make_subplots


def main():
    measurements_paths = Path("measurements")
    json_files = [f for f in measurements_paths.glob("*.json") if f.is_file()]

    json_content = []

    for json_file in json_files:
        try:
            json_content.append(json.loads(json_file.read_text()))
        except json.JSONDecodeError as e:
            print(f"Skipping {json_file.name}: {e}")

    df = pd.json_normalize(json_content)
    df["timestamp"] = pd.to_datetime(df.loc[:, "timestamp"]).dt.tz_convert(None)
    df["timestamp"] = df.loc[:, "timestamp"] + pd.Timedelta(hours=1)
    df = df.sort_values(by="timestamp")

    df.to_excel("measurements.xlsx", index=False)

    download_color, upload_color = qualitative.Plotly[:2]
    neutral_color = "#808080"

    fig = make_subplots(
        rows=2, cols=3,
        specs=[
            [{"colspan": 3}, None, None],
            [{}, {}, {}],
        ], subplot_titles=("Speed [bps]", "Packet loss [%]", "Jitter [ms]", "Bytes transferred"))

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["download.speed_bps"],
                             name="Download",
                             legend="legend",
                             line_color=download_color,
                             legendgroup="download",
                             showlegend=True, ), 1, 1)

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["upload.speed_bps"],
                             name="Upload",
                             legend="legend",
                             line_color=upload_color,
                             legendgroup="upload",
                             showlegend=True, ), 1, 1)

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["packet_loss_percent"],
                             line_color=neutral_color,
                             showlegend=False), 2, 1)
    fig.update_yaxes(range=[-0.01, 0.05], row=2, col=1)

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["ping.jitter_ms"],
                             line_color=neutral_color,
                             showlegend=False), 2, 2)

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["download.bytes_transferred"],
                             name="Download bytes transferred",
                             line_color=download_color,
                             legendgroup="download",
                             showlegend=False, ), 2, 3)

    fig.add_trace(go.Scatter(x=df["timestamp"],
                             y=df["upload.bytes_transferred"],
                             name="Upload bytes transferred",
                             line_color=upload_color,
                             legendgroup="upload",
                             showlegend=False, ), 2, 3)

    fig.write_html("dashboard.html")
    fig.show("browser")

if __name__ == "__main__":
    main()
