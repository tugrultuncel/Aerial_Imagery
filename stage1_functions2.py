import stage1_functions as s1_f1

flight_list = [
    {"mission_id": 14000, "altitude_m": 98.8,  "completed": True},
    {"mission_id": 14001, "altitude_m": 142.4, "completed": True},
    {"mission_id": 14002, "altitude_m": 152.0, "completed": False},
    {"mission_id": 15001, "altitude_m": 201.7, "completed": True},
    {"mission_id": 15006, "altitude_m": 412.9, "completed": False}
]

def calculate_area(width,height):
    area = width*height
    return area

def calculate_coverage(area,resolution):
    coverage= area/resolution
    return coverage

def meters_to_feet(meters):
    feet=meters*3.28084
    return feet

def is_valid_altitude(altitude):
    if 50<= altitude <500:
        return True
    else:
        return False
    
# print(calculate_area(100,200))
# print(calculate_area(50,75))
# print(calculate_coverage(calculate_area(70,60),calculate_area(1600,900)))
# print(calculate_coverage(12,calculate_area(720,480)))
# print(meters_to_feet(148.4))
# print(meters_to_feet(1))
# print(is_valid_altitude(235.64))
# print(is_valid_altitude(983))

def get_high_altitude_missions(flights):
    high_flight_list=[]
    for flight in flights:
        if flight["altitude_m"] >= 300:
            high_flight_list.append(flight)
    return high_flight_list

rate=0
def get_completion_rate(flights):
    count=0
    for flight in flights:
        if flight["completed"]==True:
            count+=1
    rate = (count/len(flights))*100
    return rate

def generate_mission_report(flights):
    print(f"Completion rate is {get_completion_rate(flight_list)}%")
    high=get_high_altitude_missions(flights)
    print(f"High alitute missions: {len(high)}")

    for flight in flight_list:
        s1_f1.summarize_mission(flight)

generate_mission_report(flight_list)