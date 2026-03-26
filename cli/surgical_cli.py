import requests

print("SurgiCalc CLI")

eye = input("Eye score: ")
verbal = input("Verbal score: ")
motor = input("Motor score: ")

r = requests.get(
f"http://localhost:8000/trauma/gcs?eye={eye}&verbal={verbal}&motor={motor}"
)

print("GCS:", r.json())
