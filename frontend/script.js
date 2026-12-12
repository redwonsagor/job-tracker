const searchButton = document.getElementById("searchButton");

searchButton.addEventListener("click", async function () {

    const keywords = document.getElementById("keywords").value.trim();
    const location = document.getElementById("location").value.trim();

    const status = document.getElementById("status");
    const results = document.getElementById("results");

    if (!keywords) {
        status.textContent = "Please enter at least one keyword.";
        return;
    }

    results.replaceChildren();
    status.textContent = "Searching for jobs...";
    searchButton.disabled = true;

    try {
        const response = await fetch(
            `/search?keywords=${encodeURIComponent(keywords)}&location=${encodeURIComponent(location)}`
        );

        if (!response.ok) {
            throw new Error("Search failed");
        }

        const data = await response.json();

        status.textContent = `Matching jobs: ${data.total}`;

        for (const job of data.jobs) {

            const card = document.createElement("div");
            card.className = "job-card";

            const title = document.createElement("h3");
            title.textContent = job.title;

            const company = document.createElement("p");
            company.textContent = job.company;

            const jobLocation = document.createElement("p");
            jobLocation.textContent = `Location: ${job.location || "Not specified"}`;

            const datePosted = document.createElement("p");

            const date = new Date(job.date_posted);

            datePosted.textContent = "Posted: " + (
                job.date_posted && !isNaN(date.getTime())
                    ? date.toLocaleDateString("en-GB", {
                        day: "2-digit",
                        month: "long",
                        year: "numeric",
                        timeZone: "UTC"
                    })
                    : job.date_posted || "Not specified"
            );

            const matchedKeywords = document.createElement("p");
            matchedKeywords.className = "matched-keywords";
            matchedKeywords.textContent =
                `Matched keywords: ${(job.matched_keywords || []).join(", ")}`;

            const link = document.createElement("a");
            link.href = job.url;
            link.target = "_blank";
            link.rel = "noopener noreferrer";
            link.textContent = "View Job";

            card.append(
                title,
                company,
                jobLocation,
                datePosted,
                matchedKeywords,
                link
            );

            results.appendChild(card);
        }

    } catch (error) {
        status.textContent = "Something went wrong. Please try again.";
    } finally {
        searchButton.disabled = false;
    }
});