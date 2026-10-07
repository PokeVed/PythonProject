import requests

url = "https://api.jolpi.ca/ergast/f1/current/driverstandings/"

response = requests.get(url)
data = response.json()

standings = data["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]

for driver in standings:
    name = driver["Driver"]["givenName"] + " " + driver["Driver"]["familyName"]
    points = driver["points"]
    position = driver["position"]

    print(position, name, points)