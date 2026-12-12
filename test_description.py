from database import search_database

keywords = input("Enter keywords: ").split(",")
keywords = [k.strip() for k in keywords if k.strip()]

location = input("Enter location: ").strip()

jobs = search_database(keywords, location)

for job in jobs:
    print("Title:", job["title"])
    print("Company:", job["company"])
    print("Location:", job["location"])
    print("Matched keywords:", ", ".join(job["matched_keywords"]))
    print("URL:", job["url"])
    print()

print("Matching jobs:", len(jobs))