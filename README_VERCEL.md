# CPS5745 Mesh + Furniture Explorer — Vercel deployment

This is the Vercel-compatible version of the Flask project. Vercel runs Flask through a Python serverless function; it does not run `flask run` as a permanent web server.

## Upload this folder to GitHub

Upload the **contents** of this folder to the top level (root) of a new GitHub repository. The root must contain `vercel.json`, `app.py`, `requirements.txt`, `setup_data.py`, `api/`, `templates/`, `static/`, and `data/`.

## Deploy

1. In Vercel, choose **Add New → Project**.
2. Import the new GitHub repository.
3. Framework Preset: **Other**.
4. Root Directory: `./`.
5. Leave the build command and output directory at their defaults from `vercel.json` (the configured build command runs `python setup_data.py`).
6. Click **Deploy**.

The build downloads and verifies the five instructor chair meshes and downloads the IKEA CSV. The resulting files are bundled with the Python function. Do not use `gunicorn`, `flask run`, or a Render start command on Vercel.

## If deployment fails

Open Vercel → Project → Deployments → latest deployment → **Build Logs** or **Function Logs**. The first Python traceback is the useful error. The initial build needs network access to the source files used by `setup_data.py`.
