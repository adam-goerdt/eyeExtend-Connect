import base64
import logging
import requests
import xml.etree.ElementTree as ET

# === CONFIGURATION ===
base_url = "https://ec2-3-80-119-132.compute-1.amazonaws.com/data/computer/10.102.3.71"
#base_url = "https://ec2-18-210-149-208.compute-1.amazonaws.com:10443/data/computer/taco"
username = "uiadmin"                 # Replace with actual username
password = "1redSeal1"                 # Replace with actual password

# === LOGGING SETUP ===
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# === CONSTANTS ===
REQUEST_GET_TIMEOUT = 10

def main():
    logging.debug('===> Starting RedSeal Test Script')

    # Strip any trailing slash from base_url
    base_url_clean = base_url.rstrip("/")

    # Set headers
    headers = {
        'Content-Type': "application/xml",
        'charset': 'utf-8',
        'User-Agent': "FSCT/1.16.2020",
        'X-external-service': "FORESCOUT",
    }

    # Add Basic Auth header
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode('ascii')).decode("ascii")
    headers['Authorization'] = f"Basic {encoded_credentials}"

    response = {}

    try:
        url = base_url_clean
        logging.debug(f"Making request to URL: {url}")
        resp = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=REQUEST_GET_TIMEOUT)

        if resp.status_code == 200:
            xml_data = resp.content  # This should be your XML string/bytes
            # Parse the XML
            root = ET.fromstring(xml_data)
            vulnerabilities = []
            
            for vuln in root.findall(".//Vulnerability"):
                vuln_data = {
                    "first_seen": vuln.findtext("FirstSeen"),
                    "cve": vuln.findtext("CVE"),
                    "severity": vuln.findtext("Severity"),
                    "ScannerID": vuln.findtext("ScannerID"),
                    "ScannerComments": vuln.findtext("ScannerComments"),
                    "ScannerRemediation": vuln.findtext("ScannerRemediation"),
                }
                vulnerabilities.append(vuln_data)
                
            msg_lines = []
            for v in vulnerabilities:
                msg_lines.append(
                    f"First Seen: {v['first_seen']}, "
                    f"CVE: {v['cve']}, "
                    f"Severity: {v['severity']}, "
                    f"ScannerID: {v['ScannerID']}, "
                    f"Comments: {v['ScannerComments']}, "
                    f"Remediation: {v['ScannerRemediation']}"
                )
                print(msg_lines)

        else:
            response["succeeded"] = False
            print(resp.status_code)

    except Exception as e:
        response["succeeded"] = False
        response["result_msg"] = f"Could not connect to RedSeal - {str(e)}"
        logging.debug("Cannot connect. Error : " + str(e))


if __name__ == "__main__":
    main()