import dash
from dash import Dash, html, dcc, Input, Output, State
import dash_bootstrap_components as dbc


app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True, external_stylesheets=[dbc.themes.DARKLY])

sidebar = dbc.Nav(
            [
                dbc.NavLink(
                    [
                        html.Div(page["name"], className="ms-2"),
                    ],
                    href=page["path"],
                    active="exact",
                )
                for page in dash.page_registry.values()
            ],
            vertical=False,
            pills=True,
            className="bg-light",
)




app.layout = dbc.Container([
    sidebar,
    dbc.Row([
        dbc.Col(html.Div("Thermometer",
                         style={'fontSize':15, 'textAlign':'center'}), className='app-header app-header--title')
    ]),

    html.Hr(),

    dbc.Row(
        [
            dbc.Col(
                [
                    dash.page_container
                ], xs=12, sm=12, md=12, lg=12, xl=12, xxl=12)
        ]
    )
], fluid=True)

if __name__ == '__main__':
    app.run(debug=True, port=8010)