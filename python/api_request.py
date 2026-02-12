import requests
import json

url = f"https://dogapi.dog/api/v2/facts?limit=1"

def fetch_data():
    api_request = requests.get(url)
    print(api_request.json())
    return api_request.json()

def fetch_mock_data():
    return {
            'data':[
                    {
                    'id': 'd82434f9-aa3c-4fcd-865c-c99ccf5e4a45', 
                    'type': 'fact', 
                    'attributes':{
                        'body': 'Pit bulls have been given a bad rap. BADRAP was started in the San Francisco Bay area on behalf of "pit bulls and their people" and was ranked nationally as a No. 1 high-impact nonprofit for animal welfare.'
                        }
                }
              ]
            }
#fetch_mock_data()
#fetch_data()