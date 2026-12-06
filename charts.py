"""charts.py - Plotly charts for the results."""
import plotly.express as px
import plotly.graph_objects as go
from engine import WEIGHTS


def score_bar(df):
    fig = px.bar(df.iloc[::-1], x="Score", y="Career", orientation="h", text="Score",
                 color="Score", color_continuous_scale="Teal", range_x=[0, 100],
                 title="Compatibility Score (%)")
    fig.update_layout(coloraxis_showscale=False, height=380)
    return fig


def breakdown_stack(df):
    cols = [c.title() for c in WEIGHTS]
    long = df.melt(id_vars="Career", value_vars=cols, var_name="Category", value_name="Points")
    fig = px.bar(long, x="Career", y="Points", color="Category",
                 title="Where each score comes from")
    fig.update_layout(height=420)
    return fig


def radar(row):
    cats = [c.title() for c in WEIGHTS]
    values = [row[c] / WEIGHTS[c.lower()] * 100 for c in cats]
    fig = go.Figure(go.Scatterpolar(r=values + values[:1], theta=cats + cats[:1], fill="toself"))
    fig.update_layout(polar=dict(radialaxis=dict(range=[0, 100])), height=350,
                      title=f"Match profile: {row['Career']}", showlegend=False)
    return fig
