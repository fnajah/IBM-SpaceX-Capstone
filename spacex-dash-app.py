
# ==========================================
# SPACE X LAUNCH RECORDS DASHBOARD
# IBM DATA SCIENCE CAPSTONE
# ==========================================

# TASK 0: Import libraries

import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px


# TASK 0: Load dataset

spacex_df = pd.read_csv("spacex_launch_dash.csv")

max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()


# TASK 0: Create Dash application

app = dash.Dash(__name__)


# ==========================================
# TASK 1: LAUNCH SITE DROPDOWN
# ==========================================

app.layout = html.Div(children=[

    html.H1(
        'SpaceX Launch Records Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'fontSize': 40
        }
    ),

    html.Div([

        dcc.Dropdown(
            id='site-dropdown',

            options=[
                {'label': 'All Sites', 'value': 'ALL'}
            ] + [
                {'label': site, 'value': site}
                for site in spacex_df['Launch Site'].unique()
            ],

            value='ALL',

            placeholder='Select a Launch Site here',

            searchable=True
        )

    ], style={
        'width': '80%',
        'margin': 'auto'
    }),


    # ==========================================
    # PIE CHART OUTPUT
    # ==========================================

    html.Div(
        dcc.Graph(id='success-pie-chart')
    ),


    # ==========================================
    # TASK 3: PAYLOAD RANGE SLIDER
    # ==========================================

    html.Div([

        dcc.RangeSlider(
            id='payload-slider',

            min=0,
            max=10000,
            step=1000,

            marks={
                0: '0',
                1000: '1000',
                2000: '2000',
                3000: '3000',
                4000: '4000',
                5000: '5000',
                6000: '6000',
                7000: '7000',
                8000: '8000',
                9000: '9000',
                10000: '10000'
            },

            value=[min_payload, max_payload]

        )

    ], style={
        'width': '80%',
        'margin': 'auto',
        'padding': '30px'
    }),


    # ==========================================
    # SCATTER CHART OUTPUT
    # ==========================================

    html.Div(
        dcc.Graph(id='success-payload-scatter-chart')
    )

])


# ==========================================
# TASK 2: PIE CHART CALLBACK
# ==========================================

@app.callback(

    Output(
        component_id='success-pie-chart',
        component_property='figure'
    ),

    Input(
        component_id='site-dropdown',
        component_property='value'
    )

)

def get_pie_chart(entered_site):

    filtered_df = spacex_df

    if entered_site == 'ALL':

        fig = px.pie(

            filtered_df,

            values='class',

            names='Launch Site',

            title='Total Successful Launches by Launch Site'

        )

        return fig

    else:

        filtered_df = spacex_df[
            spacex_df['Launch Site'] == entered_site
        ]

        fig = px.pie(

            filtered_df,

            names='class',

            title='Launch Outcomes for ' + entered_site

        )

        return fig


# ==========================================
# TASK 4: SCATTER CHART CALLBACK
# ==========================================

@app.callback(

    Output(
        component_id='success-payload-scatter-chart',
        component_property='figure'
    ),

    [
        Input(
            component_id='site-dropdown',
            component_property='value'
        ),

        Input(
            component_id='payload-slider',
            component_property='value'
        )
    ]

)

def get_scatter_chart(entered_site, payload_range):

    low, high = payload_range

    filtered_df = spacex_df[

        (spacex_df['Payload Mass (kg)'] >= low) &

        (spacex_df['Payload Mass (kg)'] <= high)

    ]

    if entered_site == 'ALL':

        fig = px.scatter(

            filtered_df,

            x='Payload Mass (kg)',

            y='class',

            color='Booster Version Category',

            title='Payload vs. Outcome for All Launch Sites'

        )

        return fig

    else:

        filtered_df = filtered_df[

            filtered_df['Launch Site'] == entered_site

        ]

        fig = px.scatter(

            filtered_df,

            x='Payload Mass (kg)',

            y='class',

            color='Booster Version Category',

            title='Payload vs. Outcome for ' + entered_site

        )

        return fig


# ==========================================
# RUN DASH APPLICATION
# ==========================================

if __name__ == '__main__':

    app.run(debug=False, port=8050)
