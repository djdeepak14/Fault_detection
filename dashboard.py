# dashboard.py
from dash import Dash, dcc, html
from dash.dependencies import Output, Input
import plotly.graph_objs as go
from Fault_detection import simulate_sensors, analyse_readings, overall_status, STATUS_ICONS, SENSOR_LABELS, SENSOR_UNITS

# --- DASHBOARD SETUP ---
app = Dash(__name__)
app.title = "Industrial Machine Dashboard"

app.layout = html.Div(style={"fontFamily": "Arial, sans-serif", "padding": "20px"}, children=[
    html.H1("Industrial Machine Monitoring", style={"textAlign": "center", "color": "#003366"}),
    
    html.Div(id="overall-status", style={"textAlign": "center", "fontSize": 24, "marginBottom": 20}),
    
    dcc.Graph(id="sensor-graph"),
    
    html.Div(id="fault-alerts", style={
        "color": "red",
        "whiteSpace": "pre-line",
        "fontWeight": "bold",
        "marginTop": "20px",
        "fontSize": 18
    }),
    
    dcc.Interval(id="interval-component", interval=2000, n_intervals=0)  # update every 2 sec
])

@app.callback(
    [Output("sensor-graph", "figure"),
     Output("overall-status", "children"),
     Output("fault-alerts", "children")],
    [Input("interval-component", "n_intervals")]
)
def update_dashboard(n):
    sensor_data = simulate_sensors()
    results = analyse_readings(sensor_data)
    status = overall_status(results)

    # --- SENSOR BAR GRAPH ---
    fig = go.Figure()
    for r in results:
        color = "green" if r["status"]=="OK" else "orange" if r["status"]=="WARNING" else "red"
        fig.add_trace(go.Bar(
            x=[SENSOR_LABELS[r["sensor"]]],
            y=[r["value"]],
            name=r["sensor"],
            marker_color=color,
            text=f"{r['value']} {SENSOR_UNITS[r['sensor']]}",
            textposition="auto"
        ))
    fig.update_layout(
        yaxis_title="Value",
        xaxis_title="Sensors",
        showlegend=False,
        plot_bgcolor="#f9f9f9",
        paper_bgcolor="#f9f9f9",
    )

    # --- FAULT ALERTS ---
    faults = [f"🔴 {r['fault_type']} — {r['message']}" for r in results if r["status"]=="FAULT"]
    warnings = [f"⚠️ {SENSOR_LABELS[r['sensor']]} — {r['message']}" for r in results if r["status"]=="WARNING"]
    alerts = "\n".join(faults + warnings) if faults + warnings else "✅ All sensors normal."

    return fig, f"Machine Status: {STATUS_ICONS[status]} {status}", alerts

if __name__ == "__main__":
    app.run(debug=True)