import requests
import json
from mysqldb import *
from iplist import *

DB_LOCAL = mysqldb("127.0.0.1", "root", "", "nzrp")

IPLIST = iplist()
API_URL = "http://ip-api.com/batch"

def get_user_ips(user:int = 1, doPrint = False, db: mysqldb = None):
    query = db.query(f"SELECT ID, UserID, IP FROM log_ingresos WHERE UserID = {user} AND IP != '127.0.0.1' ORDER BY ID DESC LIMIT 100;")
    for ID, _, IP in query:
        IPLIST.append(IP, ID)
    if doPrint: IPLIST.print()

def get_user_locations_response(doPrint=True):

    payload = [
    
    ]

    for value in IPLIST.get():
        payload.append(

            {
                "query" : str(value[0]),
                "fields": "country,lat,lon"
            }
        )

    payload = json.dumps(payload, ensure_ascii = False)

    # print(f"payload = {payload}")

    response = requests.post(API_URL, data=payload, headers={"Content-Type": "application/json"})

    if doPrint:
        print_response(response)

    return response

def get_user_location_changes():
    json = get_response_json(get_user_locations_response(True))

    locations = []

    count = 0

    for obj in json:
        
        new_location = [obj['lat'], obj['lon'], obj['country']]

        if new_location not in locations:
            print(f"location changed: {new_location}")
            count += 1

        locations.append(new_location)

    print(f"location changed {count} times")
        
def get_response_json(response):
    return json.loads(response.text)

def print_response(response):
    print(f"\n\nresponse = \n\n\
          \
          {json.dumps(get_response_json(response), skipkeys = True, indent = 4)}\
            \
            ")
