from pathlib import Path
import json
import pandas as pd
import trimesh
from flask import Flask, jsonify, render_template, abort

BASE = Path(__file__).resolve().parent
RAW = BASE / "data" / "raw_meshes"
CSV = BASE / "data" / "ikea.csv"
MESHES = ["chair_0884", "chair_0885", "chair_0886", "chair_0866", "chair_0869"]
app = Flask(__name__)


def load_data():
    if not CSV.exists():
        raise FileNotFoundError("Missing data/ikea.csv. Run python setup_data.py first; see README.md.")
    df = pd.read_csv(CSV)
    # Keep the fields used by the dashboard and apply explicit, reproducible cleaning.
    required = ["item_id", "name", "category", "price", "sellable_online"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"IKEA CSV is missing required columns: {missing}")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["category"] = df["category"].astype("string").str.strip()
    df["name"] = df["name"].astype("string").str.strip()
    df = df.dropna(subset=["item_id", "name", "category", "price"])
    df = df[(df["category"] != "") & (df["price"] > 0)].copy()
    df["item_id"] = df["item_id"].astype("int64")
    df["sellable_online"] = df["sellable_online"].astype("string").str.lower().map({"true": True, "false": False})
    return df


def load_mesh(model_id):
    if model_id not in MESHES:
        abort(404)
    path = RAW / f"{model_id}.off"
    if not path.exists():
        raise FileNotFoundError(f"Missing {path.name}. Run python setup_data.py first.")
    mesh = trimesh.load_mesh(path, file_type="off", process=False)
    if not isinstance(mesh, trimesh.Trimesh):
        raise ValueError(f"{model_id} did not load as a triangular mesh")
    return mesh


@app.get("/")
def index():
    df = load_data()
    categories = sorted(df["category"].dropna().unique().tolist())
    return render_template("index.html", row_count=len(df), category_count=len(categories), categories=categories)


@app.get("/api/meshes")
def mesh_list():
    result = []
    for model_id in MESHES:
        mesh = load_mesh(model_id)
        result.append({"model_id": model_id, "vertices": int(len(mesh.vertices)),
                       "triangles": int(len(mesh.faces)), "extent_xyz": [float(x) for x in mesh.extents],
                       "watertight": bool(mesh.is_watertight),
                       "coordinate_units": "ModelNet source coordinate units; physical scale is not established"})
    return jsonify(result)


@app.get("/api/mesh/<model_id>")
def mesh_geometry(model_id):
    mesh = load_mesh(model_id)
    return jsonify({"model_id": model_id, "vertices": mesh.vertices.tolist(), "triangles": mesh.faces.tolist(),
                    "coordinate_units": "ModelNet source coordinate units; physical scale is not established"})


@app.get("/api/furniture")
def furniture_data():
    df = load_data()
    # Return clean rows and let D3 perform category aggregation in the browser.
    fields = ["item_id", "name", "category", "price", "sellable_online"]
    out = df[fields].copy()
    out["sellable_online"] = out["sellable_online"].where(out["sellable_online"].notna(), None)
    return jsonify(out.to_dict(orient="records"))


@app.get("/api/summary")
def summary():
    df = load_data()
    return jsonify({"clean_rows": int(len(df)), "categories": int(df.category.nunique()),
                    "mean_price_sar": round(float(df.price.mean()), 2),
                    "median_price_sar": round(float(df.price.median()), 2),
                    "dataset_price_currency": "SAR (Saudi Riyal)",
                    "source_snapshot": "IKEA Saudi Arabia prices as displayed 2020-04-20"})


if __name__ == "__main__":
    # Debug is disabled for Colab preview and deployment.
    app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT", 5000)), debug=False)
