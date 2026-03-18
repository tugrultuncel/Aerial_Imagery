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

def get_altitude_category(altitude):
    if altitude >= 300:
        return "high"
    elif 100 < altitude < 300:
        return "mid"
    else:
        return "low"

def get_status(completed):
    if completed == True:
        return "Completed"
    else:
        return "In Progress"
    
def summarize_mission(flight):
        mission_id= flight["mission_id"]
        category= get_altitude_category(flight["altitude_m"])
        status= (get_status(flight["completed"]))
        print(f"Mission {mission_id} - {category} - {status}")

# for flight in flight_list:
#      summarize_mission(flight)