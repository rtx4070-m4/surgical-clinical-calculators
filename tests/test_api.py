import requests

def test_gcs():
    r = requests.get("http://localhost:8000/trauma/gcs?eye=4&verbal=5&motor=6")
    assert r.json()["GCS"] == 15
