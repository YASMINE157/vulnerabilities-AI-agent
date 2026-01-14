import json
import os
from fetch_cves import fetch_recent_cves
from filter_ot import is_ot_related  
from ai_agent import analyze_ot_risk

def run_agent():
    # ensure output directory exists
    if not os.path.exists("output"):
        os.makedirs("output")

    print("Fetching CVEs...")
    vulnerabilities = fetch_recent_cves() 
    results = []

    for item in vulnerabilities:
        cve_data = item.get("cve", {})
        cve_id = cve_data.get("id")
        
        # extract full description text
        descriptions = cve_data.get("descriptions", [])
        full_text = " ".join([d.get("value", "") for d in descriptions])

        # filter OT related CVEs
        if is_ot_related(full_text):
            print(f"Found OT related CVE: {cve_id}. Analyzing with AI...")
            
            #extract CVSS score
            metrics = cve_data.get("metrics", {}).get("cvssMetricV31", [{}])[0]
            cvss_score = metrics.get("cvssData", {}).get("baseScore", "N/A")

            # ai analysis
            analysis = analyze_ot_risk(cve_id, full_text)
            
            results.append({
                "cve_id": cve_id,
                "cvss": cvss_score,
                "published_date": cve_data.get("published"),
                "description": full_text,
                "OT_Risk_Analysis": analysis
            })

    # save results to json file
    with open("output/cve_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"Agent run complete. Found {len(results)} OT threats.")

if __name__ == "__main__":
    run_agent()