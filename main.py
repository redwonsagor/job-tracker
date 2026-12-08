import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time


def search_jobs(keywords, location):

    url = "https://jobs.nordex-online.com/search/"

    jobs = {}
    startrow = 0

    # Collect all jobs
    while True:

        response = requests.get(
            url,
            params={"startrow": startrow},
            timeout=30
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        previous_count = len(jobs)

        for link in soup.find_all("a", href=True):
            if link["href"].startswith("/job/"):
                title = link.get_text(strip=True)
                job_url = urljoin(url, link["href"])

                if title:
                    jobs[job_url] = title

        new_jobs = len(jobs) - previous_count

        if new_jobs == 0:
            break

        startrow += 25
        time.sleep(2)

    # Filter jobs
    matched_jobs = []

    for job_url, title in jobs.items():
        if any(keyword.lower() in title.lower()
               for keyword in keywords):
            if location.lower() in job_url.lower():
                matched_jobs.append({
                    "company": "Nordex",
                    "title": title,
                    "url": job_url
                })

    return matched_jobs