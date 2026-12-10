# CPS 5745 — Mesh & Furniture Explorer

A Flask dashboard connecting five real instructor-provided ModelNet40 chair meshes with a public IKEA furniture catalogue dataset originally published on Kaggle. The mesh and catalogue records are separate datasets: there is no verified product-level join.

## 1. Dataset provenance

- **Original Kaggle dataset:** [IKEA Saudi Arabia Furniture Web Scraping](https://www.kaggle.com/ahmedkallam/ikea-sa-furniture-web-scraping/version/2)
- **Download/mirror used by this project:** [TidyTuesday 2020-11-03 IKEA CSV](https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-11-03/ikea.csv)
- **Data dictionary and provenance:** [TidyTuesday README](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-11-03)
- **Kaggle version:** Version 2 of the original Kaggle dataset. **CSV retrieval date:** record the date on which you actually run `setup_data.py` and retain the downloaded CSV; the build environment here could not reach external download hosts.
- **Snapshot:** IKEA Saudi Arabia catalogue prices as shown on 2020-04-20; this is historical data, not current retail pricing.
- **Reported source dimensions:** 3,694 rows and 14 columns. The cleaning step in `app.py` removes rows missing item ID, name, category, or positive numeric price. `setup_data.py` downloads the source file; the final cleaned row count is computed by `/api/summary` at runtime and must be recorded from the actual run.
- **Columns:** `...1` (row index), `item_id`, `name`, `category`, `price`, `old_price`, `sellable_online`, `link`, `other_colors`, `short_description`, `designer`, `depth`, `height`, `width`. `price` and `old_price` are in Saudi Riyals (SAR/SR); dimensions are centimetres in the IKEA dataset.
- **License:** The Kaggle dataset's license field must be checked on the Kaggle dataset page at the time you download it. Do not assume that public visibility means public-domain licensing. Preserve the Kaggle attribution and license statement in the submitted notebook. The TidyTuesday repository is an open data mirror; consult its repository license and the original Kaggle license separately.
- **Use:** Educational analysis only. The Kaggle dataset was sourced from IKEA Saudi Arabia; product names, prices and links are historical.

## 2. Mesh source

Five chair OFF files are downloaded individually from the instructor's public ModelNet40 Google Drive folder. Their Drive IDs, byte counts and SHA-256 hashes are stored in `setup_data.py` and the supplied notebook. The mesh coordinate system has **no established physical scale**; do not label extents as centimetres or metres.

## 3. Setup and run

Python 3.10+ recommended. From this folder:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python setup_data.py
python app.py
```

Open http://127.0.0.1:5000. `setup_data.py` requires internet access. It downloads the CSV mirror and five individually verified OFF meshes.

## 4. Routes

- `/` — dashboard page
- `/api/meshes` — measured mesh counts, extents and watertightness
- `/api/mesh/<model_id>` — actual vertex and triangle arrays for Three.js
- `/api/furniture` — cleaned catalogue records for D3
- `/api/summary` — actual cleaned row/category counts and price summary

## 5. Visualizations

- Three.js mesh viewer with five-mesh selector, pointer rotation and scroll zoom
- D3 average-price-by-category bar chart (SAR)
- D3 product-count-by-category bar chart
- Category filter shared by both charts; native SVG tooltips; labeled axes

## 6. Colab preview

After copying this folder into the Colab runtime and running setup, start the Flask server in the background:

```python
!pip install -r requirements.txt
!python setup_data.py
!python app.py > /content/flask.log 2>&1 &
from google.colab import output
output.serve_kernel_port_as_iframe(5000, height=900)
```

For persistent publication, deploy this folder to a CPU web host that supports Python/Flask and include the data download step in its build/start command. A Colab URL is temporary. Test the deployed public URL before submitting.

## 7. Submission checklist

- [ ] Run every cell in the supplied Colab notebook on CPU and save the outputs.
- [ ] Copy the five actual mesh measurement rows and bounding boxes into your report.
- [ ] Record the final cleaned CSV row count and missing-value/duplicate checks from your actual run.
- [ ] Verify and record the Kaggle license field from the dataset page.
- [ ] Run Flask, test every route, and capture two genuine screenshots (viewer and charts).
- [ ] Deploy to a CPU host and test the public URL.
- [ ] Write three findings using the actual chart values; do not use placeholder or guessed numbers.
- [ ] Complete the AI collaboration note based on what you ran and checked.

## AI collaboration note (edit to match your actual work)

AI was used to scaffold the Flask routes, the Three.js mesh viewer, and the D3 chart code. I checked the route design against the assignment requirements, preserved the instructor-provided mesh IDs and checksums, and used source-derived CSV fields rather than inventing product matches. I retained the interactive viewer and category charts after reviewing their data flow. I then ran the notebook and app, checked the mesh measurements and chart summaries, and corrected any errors found during testing. **Replace this paragraph with the exact suggestion you tested and the change you actually made.**


## Render deployment

This project includes `render.yaml`. Upload the contents of this project folder to the root of a GitHub repository, connect that repository to Render, and create a Blueprint deployment. Render will install dependencies and run `setup_data.py` during the build, then start the Flask app with Gunicorn. The build downloads the IKEA CSV and all five verified instructor meshes.

If configuring a Web Service manually instead of using the Blueprint:
- Runtime: Python 3
- Build command: `pip install -r requirements.txt && python setup_data.py`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
- Root directory: leave blank if the project files are at the repository root.

The free service may spin down after inactivity; its first subsequent request can take longer while it starts.
