from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import json
import vuelos
import os

app = Flask(__name__)
CORS(app)

SERPAPI_KEY = "9d7d027cff59c9d81a06238f00abeb0574471f5da88e2ad8b7b5021c7002d8af"

def searchdepartingflights(params):
    url = "https://serpapi.com/search.json"
    response=requests.get(url, params=params)
    return response


@app.route("/api/flights")
def get_flights():
    origin = request.args.get("departure_id")
    destination = request.args.get("arrival_id")
    departure_date = request.args.get("outbound_date")
    return_date = request.args.get("return_date")
    # url = "https://serpapi.com/search.json"

    print("ARGS:", request.args.get("arrival_id"))

    params ={
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": departure_date,
        "return_date": return_date,
        "currency": "MXN",
        "hl": "en",
        "api_key": "9d7d027cff59c9d81a06238f00abeb0574471f5da88e2ad8b7b5021c7002d8af"
    }

    resultados = vuelos.searchflights(params)

    # response = searchdepartingflights(params)
    # response=requests.get(url, params=params)
    # data=response.json()

    # print(json.dumps(data, indent=2))

    # return jsonify(data)

    return resultados

@app.route("/api/hotels")
def get_hotels():
    location = request.args.get("location")
    check_in = request.args.get("check_in")
    check_out = request.args.get("check_out")
    qty_people = request.args.get("people")
    url = "https://serpapi.com/search.json"

    params ={
        "engine": "google_hotels",
        "q": location + "+hotels",
        "check_in_date": check_in,
        "check_out_date": check_out,
        "adults": qty_people,
        "currency": "MXN",
        "hl": "en",
        "api_key": "9d7d027cff59c9d81a06238f00abeb0574471f5da88e2ad8b7b5021c7002d8af"
    }

    response=requests.get(url, params=params)
    data=response.json()

    print(data)

    return jsonify(data)

if __name__=="__main__":
    app.run(debug=True, port=5000)