import json
from datetime import datetime, timezone


def convertFromFormat1(jsonObject):
    # IMPLEMENT: Convert flat format with unix timestamp and path-string location
    location_str = jsonObject["location"]
    parts = location_str.split("/")

    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],  # already unix int
        "location": {
            "country": parts[0] if len(parts) > 0 else "",
            "city":    parts[1] if len(parts) > 1 else "",
            "area":    parts[2] if len(parts) > 2 else "",
            "factory": parts[3] if len(parts) > 3 else "",
            "section": parts[4] if len(parts) > 4 else "",
        },
        "data": {
            "status":      jsonObject["operationStatus"],
            "temperature": jsonObject["temp"],
        },
    }


def convertFromFormat2(jsonObject):
    # IMPLEMENT: Convert nested format with ISO timestamp and separate location fields
    iso = jsonObject["timestamp"]
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    unix_ts = int(dt.timestamp())

    return {
        "deviceID":   jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp":  unix_ts,
        "location": {
            "country": jsonObject["country"],
            "city":    jsonObject["city"],
            "area":    jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"],
        },
        "data": {
            "status":      jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"],
        },
    }



with open("data-1.json") as f:
    data1 = json.load(f)

with open("data-2.json") as f:
    data2 = json.load(f)

with open("data-result.json") as f:
    expected = json.load(f)

result1 = convertFromFormat1(data1)
result2 = convertFromFormat2(data2)

errors = []

def check(label, result, expected):
    if result != expected:
        errors.append(f"FAIL [{label}]\n  Expected: {expected}\n  Got:      {result}")

check("convertFromFormat1", result1, expected)
check("convertFromFormat2", result2, expected)

if errors:
    for e in errors:
        print(e)
    print(f"\n{len(errors)} test(s) FAILED")
else:
    print("All tests passed!")
