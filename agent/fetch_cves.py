import requests
from datetime import datetime, timedelta
# NVD API endpoint
NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"

# Function to fetch recent CVEs from NVD
def fetch_recent_cves(minutes=10):
    """
    Fetch CVEs published in the last 'minutes' minutes from NVD.

    Args:
        minutes (int): Number of minutes to look back for CVEs.

    Returns:
        list: A list of CVE items.
    """
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(minutes=minutes)
    
    params = {
        "pubStartDate": start_date.isoformat() + "Z",
        "pubEndDate": end_date.isoformat() + "Z",
        "resultsPerPage": 2000  # Adjust as needed
    }
    
    response = requests.get(NVD_URL, params=params)
    response.raise_for_status()
    
    data = response.json()
    return data.get("vulnerabilities", [])

if __name__ == "__main__":
    recent_cves = fetch_recent_cves(10)
    print(f"Fetched {len(recent_cves)} CVEs in last 10 minutes")
