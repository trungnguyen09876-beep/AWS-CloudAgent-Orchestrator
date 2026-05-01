import requests
import base64

# Define the necessary parameters
client_id = '6shvelfda7k5q7l229tnoahmjv'
client_secret = '1e3hdc25tf6qp3mbluo6pun1jgikr2orq0km69n387ig80ljogdd'
redirect_uri = 'https://kientrucsugiaiphap.com'
token_endpoint = 'https://d84l1y8p4kdic.cloudfront.net/oauth2/token'
authorization_code = 'bf2c8af0-74b5-4dee-a5a8-6df24788bbed'

# Encode the client ID and client secret
client_credentials = f"{client_id}:{client_secret}"
encoded_credentials = base64.b64encode(client_credentials.encode('utf-8')).decode('utf-8')

# Prepare the request headers and body
headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Authorization': f'Basic {encoded_credentials}'
}

body = {
    'grant_type': 'authorization_code',
    'code': authorization_code,
    'redirect_uri': redirect_uri
}

# Make the POST request to the token endpoint
response = requests.post(token_endpoint, headers=headers, data=body)

# Check if the request was successful
if response.status_code == 200:
    tokens = response.json()
    id_token = tokens.get('id_token')
    access_token = tokens.get('access_token')
    refresh_token = tokens.get('refresh_token')
    print('ID Token:', id_token)
    print('Access Token:', access_token)
    print('Refresh Token:', refresh_token)
else:
    print('Failed to exchange authorization code for tokens:', response.text)