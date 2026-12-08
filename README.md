# JobTracker

A web-based job search application that retrieves and filters job listings from company career portals.

## Features

- Live job extraction from the Nordex career portal
- Custom keyword and location filtering
- Automatic pagination
- Duplicate URL removal
- Direct links to job postings
- Browser-based user interface

## Technologies

- Python
- FastAPI
- BeautifulSoup
- Requests
- Uvicorn
- HTML, CSS and JavaScript

## Installation

```bash
pip install -r requirements.txt
```

## Run the application

```bash
python -m uvicorn server:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## Future Improvements

- Multiple company career portals
- Improved search performance
- Job description and location extraction
- Saved search preferences
- New job notifications
- Automated job monitoring

## Version

V1.0 – Initial working prototype

## Author

Mir Md Redwon Sagor