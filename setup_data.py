"""Download the five instructor meshes and the public IKEA CSV mirror."""
from pathlib import Path
import hashlib
import urllib.request
import gdown

BASE = Path(__file__).resolve().parent
RAW = BASE / "data" / "raw_meshes"
RAW.mkdir(parents=True, exist_ok=True)
CSV = BASE / "data" / "ikea.csv"
CSV_URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-11-03/ikea.csv"
MESH_SOURCES = [
 ("chair_0884", "1ZpT1uXSkNNT0UT42ylB676PQCt8kx5EY", 18068, "dc6d5168895b5e8b91e25e8e9506554856be8c43b9e87420bb62e978404380aa"),
 ("chair_0885", "1y2IEM3p5dY99LP0Gctcda2Y4Jx-oMJDf", 58306, "a5b7251805961d9dc8059b1598f09107f83fc3fb45b30de40e79313685559bc2"),
 ("chair_0886", "1x62E5DsiFvTqEmcJozQrSqJzvrB-A7Mp", 131710, "1f8e4b972088dc7579034e8f93d30c27fcfb6957e8b1494ceca439dcb3e99856"),
 ("chair_0866", "1znn9XRNgbyWYDSfMMmq8_LTaM7j-D08m", 107147, "0736d01b8e2c883d384e42e9e84bbf3d4496284a63a077e145b62d06ffce7799"),
 ("chair_0869", "1u-iLiUTV_JeLq2nqkE6Wee7o6gmcJsPK", 45410, "86f03419c765bc1d6eec5bbd65067ad3bf3b881b0badac52f57ba16c8e9b4275"),
]

def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

if not CSV.exists():
    print('Downloading IKEA CSV mirror...')
    urllib.request.urlretrieve(CSV_URL, CSV)
    print('Saved', CSV)
else:
    print('Using existing', CSV)

for name, drive_id, expected_size, expected_hash in MESH_SOURCES:
    target=RAW/f'{name}.off'
    if target.exists() and target.stat().st_size==expected_size and sha256(target)==expected_hash:
        print('Verified cached mesh:', target.name)
        continue
    tmp=target.with_suffix('.off.part')
    print('Downloading', target.name)
    result=gdown.download(id=drive_id, output=str(tmp), quiet=False, use_cookies=False)
    if result is None or not tmp.exists():
        raise RuntimeError(f'Download failed for {name}; retry or open its instructor Drive link.')
    if tmp.stat().st_size != expected_size or sha256(tmp) != expected_hash:
        tmp.unlink(missing_ok=True)
        raise ValueError(f'Integrity check failed for {name}; do not change expected checksum.')
    tmp.replace(target)
    print('Verified', target.name)
print('Data setup complete.')
