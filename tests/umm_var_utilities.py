"""Utility functions for harmony-autotester pytest test suites."""

import json
import requests
from datetime import datetime
from typing import Any
from urllib import request
from urllib.parse import urlsplit


def get_visualization_variable(
    capabilities: dict[str, Any],
) -> str:
    """Returns the name of a variable that can be used for filtering."""
    visualization_variable = None
    collection_variables = capabilities.get('variables', [])
    if len(collection_variables) == 0:
        return visualization_variable

    # Create CMR Search URL to get varaiables
    res = urlsplit(capabilities['services'][0]['href'])
    cmr_root = f'{res.scheme}://{res.netloc}'
    cmr_url = f'{cmr_root}/search/variables.umm_json?page_size=100'

   #foo = ""
   # for variable in collection_variables:
   #     foo += f'&concept_id={variable["href"].split("/")[-1]}'
   # print(f'foo {foo}')
    query_params = {
        "concept_id": [variable['href'].split('/')[-1] for variable in collection_variables]
    }
    print(f"\nquery_params {query_params}")
    print(cmr_url)
    cmr_response = requests.get(cmr_url, params=query_params)
    print(cmr_response.ok)
    if cmr_response.ok:
        cmr_results = cmr_response.json()
        #cmr_results = json.loads(cmr_response.read().decode('utf-8'))
        
        for item in cmr_results['items']:
            umm = item.get('umm', None)
            for related_url in item.get('umm', {}).get('RelatedURLs', []):
                if related_url ['URLContentType'] == 'VisualizationURL':
                        print(f"returning {umm['Name']}")
                        return umm['Name']
    return visualization_variable
