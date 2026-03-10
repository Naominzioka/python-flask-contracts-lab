#!/usr/bin/env python3
from flask import Flask, request, current_app, g, make_response

contracts = [{"id": 1, "contract_information": "This contract is for John and building a shed"},
             {"id": 2, "contract_information": "This contract is for a deck for a buisiness"},
             {"id": 3, "contract_information": "This contract is to confirm ownership of this car"}]

customers = ["bob","bill","john","sarah"]

app = Flask(__name__)

@app.route('/')
def home():
    return 'Welcome to contract home page', 200

@app.route('/contract/<id>')
def contractor(id):
    """id from the url is a string by default.Urls are always string by default so 
    we convert the id to an integer to retrieve the contract details"""
    int_id = int(id)
    #search for the contract with the matching id
    results = [c for c in contracts if c["id"] == int_id]
    if not results:
        #return 404 if no contract matches the id
        status_code = 404
        return f"{status_code}", status_code
    else:
        #return the contract info found in the first match
        status_code = 200
        return f'{results[0]["contract_information"]}', status_code

    
    
@app.route('/customer/<customer_name>')
def customer_info(customer_name):
    #search the list for an exact name match
    result = [n for n in customers if n == customer_name]
    if not result:
        #customer name not found
        status_code = 404
        return f"{status_code}", status_code
    else:
        #204 is no content:the request was processed successfully,
        # but it's not returning any content(it just checks for a "check" or "exists" call)
        status_code = 204
        return f'', status_code
    
    
    
    
    

if __name__ == '__main__':
    app.run(port=5555, debug=True)
