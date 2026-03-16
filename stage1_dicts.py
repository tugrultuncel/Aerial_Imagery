flight_mission={
    "mission_id":14005,
    "location":"BaselCHE",
    "altitude_m":148.4,
    "imagery_type":"eos",
    "completed":False,
}

print(flight_mission)
print(flight_mission["location"])
print(flight_mission["altitude_m"])
flight_mission["altitude_m"]=150.0
print(flight_mission["altitude_m"])
flight_mission['pilot']="tuli"
print(flight_mission["pilot"])
print(flight_mission.keys())
print(flight_mission.values())
print("imagery_type" in flight_mission)