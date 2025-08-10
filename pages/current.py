import pandas as pd
from dash import Dash, html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
from datetime import datetime, date


from utilities import (
    df_all
)

current_data_card = dbc.Card(
    [
        # dbc.CardHeader("Age Groups by Census Tract", className="card-header"),
        # dbc.CardHeader(id="map-card-header", className="card-header"),
        dbc.CardBody([
            html.Div([
                dbc.Row([
                    html.Div(id='current-data')
                ])
            ])
        ])
    ],
    style={"height": 400},
    className="cp-map-card"
)

layout = dbc.Container([
    dbc.Row([
        html.Div([
            current_data_card
        ])
    ])
], fluid=True)


