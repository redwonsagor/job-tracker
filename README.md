# JobTracker

A web-based job search application that collects job listings directly from company career portals and enables fast keyword-based searching across job titles and descriptions.

## Features

- Automatic job collection from the Nordex career portal
- SQLite database integration
- Full job description extraction
- Actual job location and publication date extraction
- Automatic pagination
- Incremental job collection
- Duplicate URL prevention
- Active and inactive job tracking
- Keyword matching across job titles and descriptions
- Optional location filtering
- Search result ranking by the number of matched keywords
- Highlighted matched keywords
- Direct links to original job postings
- Browser-based user interface

## Technologies

- Python
- SQLite
- FastAPI
- BeautifulSoup
- Requests
- Uvicorn
- HTML, CSS and JavaScript

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Database Initialization

Create or update the local SQLite database:

```bash
python database.py
```

The database file `jobs.db` is generated locally and is excluded from Git version control.

## Job Collection

Collect job listings and store them in the database:

```bash
python collector.py
```

The initial collection may take considerably longer because all job descriptions must be downloaded.

Subsequent collections retrieve only previously unstored jobs and update job availability.

## Run the Application

Start the local server:

```bash
python -m uvicorn server:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## Search Example

Keywords: SAP, Python, Power BI

Location: Hamburg

The application searches stored job titles and descriptions, filters results by location and ranks jobs by the number of matched keywords.

## Testing Results

- 532 job listings discovered
- 531 job listings successfully stored
- Zero missing locations among stored jobs
- Zero missing descriptions among stored jobs
- Database-based search successfully tested

## Known Limitations

- Currently supports only the Nordex career portal
- One job extraction failed during testing
- Existing job descriptions are not automatically refreshed
- Keyword matching uses OR-based substring matching
- Duplicate vacancies published under different URLs may appear
- Expired job detection requires further testing

## Future Improvements

- Multiple company career portals
- Reusable recruitment platform scrapers
- Concurrent job collection
- Employment-type filtering
- Advanced keyword matching
- Improved duplicate detection
- Scheduled job collection
- Saved search preferences
- Email notifications for new matching jobs
- Online deployment

## Version History

### V1.1 - Database Integration and Description-Based Search

Introduced persistent job storage, description-based keyword matching, incremental collection, availability tracking and improved search result presentation.

### V1.0 - Initial Working Prototype

Introduced live job extraction, title-based keyword filtering, pagination and a browser-based user interface.

## Author

Mir Md Redwon Sagor