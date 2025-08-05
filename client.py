import requests





def post(data: dict, endpoint: str):

    request = requests.post(url=endpoint, json=data)
    request.raise_for_status()
    response = request.json()

    print(response)




data= {
  "to": "0xdfadsfdsjflkdkfjadklsjf;dkslf",
  "amount": 0.01
}



post(data=data, endpoint='http://localhost:8000/send/')