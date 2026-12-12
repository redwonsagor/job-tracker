import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from job_details import get_job_details
from database import (
    create_database,
    update_database,
    save_job,
    get_existing_urls,
    update_job_status
)
import time

create_database()
update_database()

url = "https://jobs.nordex-online.com/search/"

job_urls = set()
startrow = 0

# Collect all available job URLs
while True:

    response = requests.get(
        url,
        params={"startrow": startrow},
        timeout=30
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    previous_count = len(job_urls)

    for link in soup.find_all("a", href=True):
        if link["href"].startswith("/job/"):
            job_urls.add(urljoin(url, link["href"]))

    if len(job_urls) == previous_count:
        break

    startrow += 25
    time.sleep(2)

# Compare website jobs with database jobs
existing_urls = get_existing_urls()
new_urls = job_urls - existing_urls

print("Total jobs found:", len(job_urls))
print("Existing jobs:", len(job_urls & existing_urls))
print("New jobs to collect:", len(new_urls))

saved = 0
failed = 0

# Download only new jobs
for index, job_url in enumerate(sorted(new_urls), start=1):

    try:
        job = get_job_details(job_url)

        if job["title"] and job["company"] and job["description"]:
            save_job(**job)
            saved += 1
            print(f"[{index}/{len(new_urls)}] Saved: {job['title']}")
        else:
            failed += 1
            print("Missing information:", job_url)

    except requests.RequestException as error:
        failed += 1
        print("Request failed:", job_url, error)

    time.sleep(2)

# Update availability with a basic safety check
if job_urls and len(job_urls) >= len(existing_urls) * 0.9:
    update_job_status(job_urls)
else:
    print("Unexpected job count. Status update skipped.")

print("\nCollection completed.")
print("New jobs saved:", saved)
print("Failed:", failed)