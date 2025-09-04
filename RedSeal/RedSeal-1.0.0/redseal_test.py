
# Resolve script for CounterACT
import urllib.request,urllib.error
import base64
import logging
import json
import requests

REQUEST_GET_TIMEOUT = 10


logging.debug('===>Starting RedSeal Test Script')
# Defining Variables
resp = None

# Obtaining Global Variables
base_url = params.get("connect_redseal_url").rstrip("/")
username = params.get("connect_redseal_username")
password = params.get("connect_redseal_password")
ctx = ssl_context


# Defining Headers and Adding Authentication header-----
headers = {
    'Content-Type': "application/xml",
    'charset': 'utf-8',
    'User-Agent': "FSCT/1.16.2020",
    'X-external-service': "FORESCOUT",
    }
credentials = ('%s:%s' % (username, password))
encoded_credentials = base64.b64encode(credentials.encode('ascii'))
headers['Authorization'] = 'Basic %s' % encoded_credentials.decode("ascii")

#-------------------------End of Headers

response = {}
properties = {}

try:
    url = "https://" + base_url + "/data"
    resp = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=REQUEST_GET_TIMEOUT)
    if resp.status_code == 200 :
        response["succeeded"] = True
        response["result_msg"] = "Successfully connected to RedSeal: " + url
    else:
        response["succeeded"] = False
        response["result_msg"] = "Could not connect to RedSeal"
except Exception as e:
    response["succeeded"] = False
    error = str(e)
    response["result_msg"] = "Could not connect to RedSeal - "+error
    logging.debug("Cannot connect. Error : " + error)

logging.debug('===>End of RedSeal Test Script')
