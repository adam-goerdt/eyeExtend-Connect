
# Resolve script for CounterACT
import urllib.request,urllib.error
import base64
import logging
import json
import requests
import xml.etree.ElementTree as ET

REQUEST_GET_TIMEOUT = 10

# Defining Variables
resp = None

# Obtaining Global Variables
base_url = params.get("connect_redseal_url").rstrip("/")
username = params.get("connect_redseal_username")
password = params.get("connect_redseal_password")
target_ip = params.get("connect_redseal_target_ip")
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
    url = "https://" + base_url + "/data/computer/" + target_ip
    resp = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=REQUEST_GET_TIMEOUT)
    if resp.status_code == 200 :
        response["succeeded"] = True
        if resp.status_code == 200:
            xml_data = resp.content           
            root = ET.fromstring(xml_data)
            
            #Array to store vulnerability result data
            vulnerabilities = []
            
            for vuln in root.findall(".//Vulnerability"):
                vuln_data = {
                    "first_seen": vuln.findtext("FirstSeen"),
                    "cve": vuln.findtext("CVE"),
                    "severity": vuln.findtext("Severity"),
                    "pluginID": vuln.findtext("ScannerID"),
                    "comments": vuln.findtext("ScannerComments"),
                    "remediation": vuln.findtext("ScannerRemediation"),
                }
                vulnerabilities.append(vuln_data)
                
except Exception as e:
    response["succeeded"] = False
    error = str(e)
    logging.error("Cannot connect. Error : " + error)

