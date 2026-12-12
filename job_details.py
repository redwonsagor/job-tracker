import requests
from bs4 import BeautifulSoup


def get_job_details(url):

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find(attrs={"itemprop": "title"})
    company = soup.find(attrs={"itemprop": "hiringOrganization"})
    date = soup.find(attrs={"itemprop": "datePosted"})
    description = soup.find(attrs={"itemprop": "description"})

    # Location format 1
    location_element = soup.find(attrs={"itemprop": "streetAddress"})
    location = location_element.get("content") if location_element else None

    # Location format 2
    if not location:
        location_parts = []

        for field in ["addressLocality", "addressRegion",
                      "addressCountry", "postalCode"]:

            element = soup.find(attrs={"itemprop": field})

            if element and element.get("content"):
                location_parts.append(element["content"])

        location = ", ".join(location_parts) or None

    return {
        "title": title.get_text(strip=True) if title else None,
        "location": location,
        "company": company.get("content") if company else None,
        "date_posted": date.get("content") if date else None,
        "description": description.get_text(separator=" ", strip=True) if description else None,
        "url": url
    }


def get_job_description(url):
    return get_job_details(url)["description"]