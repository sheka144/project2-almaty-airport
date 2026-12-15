"""Download the raw weather reports (METAR) of Almaty airport, ICAO code UAAA.

Source: Iowa Environmental Mesonet (Iowa State University), ASOS/METAR archive.
It stores the official aerodrome reports that every airport sends to the
worldwide aviation network. No login is needed.

Run:  python download_data.py
Result: data_raw.csv, saved exactly as the server returns it.
"""
import urllib.request

STATION = "UAAA"                       # Almaty International Airport
FIRST_DAY = (2021, 7, 1)               # five full years, so five full winters
LAST_DAY = (2026, 7, 1)                # the end day is not included

url = (
    "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
    f"?station={STATION}&data=all"
    f"&year1={FIRST_DAY[0]}&month1={FIRST_DAY[1]}&day1={FIRST_DAY[2]}"
    f"&year2={LAST_DAY[0]}&month2={LAST_DAY[1]}&day2={LAST_DAY[2]}"
    "&tz=Etc%2FUTC&format=onlycomma&latlon=no&elev=no"
    "&missing=M&trace=T&direct=no&report_type=3&report_type=4"
)

print("Downloading", url)
with urllib.request.urlopen(url, timeout=600) as answer:
    text = answer.read().decode("utf-8")

with open("data_raw.csv", "w", encoding="utf-8", newline="") as f:
    f.write(text)

print("Saved data_raw.csv:", text.count("\n") - 1, "reports")
