import requests
import pandas as pd

# RemoteOK API endpoint
url = "https://remoteok.com/api"

# Send GET request
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})

# Parse JSON response
data = response.json()

# The first item is metadata, so skip it
jobs = data[1:]

# Extract required fields
job_list = []
for job in jobs:
    job_list.append({
        "Company Name": job.get("company", ""),
        "Job Role": job.get("position", ""),
        "Location": job.get("location", ""),
        "Features/Tags": ", ".join(job.get("tags", []))
    })

# Create DataFrame
df = pd.DataFrame(job_list)

# Save to CSV
df.to_csv("remoteok_jobs.csv", index=False, encoding="utf-8")

print("✅ Data collection complete! Saved as remoteok_jobs.csv")
