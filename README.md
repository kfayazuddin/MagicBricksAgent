# MagicBricks Rental Search Bot

Automates the MagicBricks.com rental search flow end-to-end with no human interaction:

1. Opens magicbricks.com and switches to the **Rent** tab
2. Searches location "Bellandur, Bangalore"
3. Filters to **3 BHK** only
4. Sets budget range **₹30,000 - ₹50,000**
5. Runs the search
6. Selects the **5th** property card from the results
7. Opens its Share panel and extracts the share link

The extracted link is printed to the console and saved as JSON in `results/`.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

## Run

```
python -m magicbricks_agent.main
```

Add `--headless` to run without a visible browser window:

```
python -m magicbricks_agent.main --headless
```

## Results

Each run prints the share link to the console and writes a timestamped file to
`results/share-link-<epoch>.json` containing the search parameters, the link, and a UTC timestamp.
