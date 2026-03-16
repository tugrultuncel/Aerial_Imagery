flight_list=[
    {
    "mission_id":14000,
    "altitude_m":98.8,
    "completed":True
},
{
    "mission_id":14001,
    "altitude_m":142.4,
    "completed":True
},
{
    "mission_id":14002,
    "altitude_m":152.0,
    "completed":False
},
{
    "mission_id":15001,
    "altitude_m":201.7,
    "completed":True
},
{
    "mission_id":15006,
    "altitude_m":412.9,
    "completed":False
}]

for flight in flight_list:
    if flight["altitude_m"] > 300:
        print(f"flight number {flight["mission_id"]} is High Altitude")
    elif 300>=flight["altitude_m"]>100:
        print(f"flight number {flight["mission_id"]} is Mid Altitude")
    else:
        print(f"flight number {flight["mission_id"]} is Low Altitude")

    if flight["completed"] == True:
        flight["status"]="completed"
    else:
        flight["status"]="in progress"
    print(flight["status"])

print(f"mission count:{len(flight_list)}")