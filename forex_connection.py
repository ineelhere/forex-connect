import streamlit as st
from streamlit.connections import ExperimentalBaseConnection
import pandas as pd
import requests

class forex_connection(ExperimentalBaseConnection):
    def __init__(self, connection_name, **kwargs):
        super().__init__(connection_name, **kwargs)

    def _connect(self):
        # This method is called when the connection is initialized.
        # For this example, we don't need any setup or initialization,
        # so we leave it empty.
        pass

    def get_data_source_df(self):
        # The endpoint serves the European Central Bank reference rates only
        data = {
            'Abbreviation': ['ecb'],
            'Full_Name': ['European Central Bank']
        }
        return pd.DataFrame(data)
    
    @st.cache_data()
    def query(_self, base=None, symbols=None, places=None, source=None):
        base_url = 'https://allratestoday.com/api/compat/exchangerate-host/latest'
        params = {'base': base} if base else {'base': 'USD'}

        # Add optional parameters to the request if provided
        if symbols:
            params['symbols'] = symbols
        if places:
            params['places'] = places
        if source:
            params['source'] = source

        try:
            response = requests.get(base_url, params=params)

            # Check if the request was successful (status code 200)
            if response.status_code == 200:
                data = response.json()

                # Extract rates data from the response
                rates = data.get('rates', {})

                # Convert the rates data to a DataFrame
                df = pd.DataFrame.from_dict(rates, orient='index', columns=['Rate'])

                return df
            else:
                st.error(f"Failed to retrieve data. Status code: {response.status_code}")
                return None

        except requests.exceptions.RequestException as e:
            st.error(f"Failed to retrieve data. Error: {e}")
            return None
