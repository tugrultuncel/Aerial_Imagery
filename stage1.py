# name = "tuli"
# city = "krakow"
# years_of_experience = 4
# learning_python = True

# print(f"My name is {name}, I live in {city} and I have {years_of_experience} years in Aerial Imagery.\n"
#       f" I am learning Python: {learning_python}")

# print(f"type of name: {type(name)}")
# print(f"type of city: {type(city)}")
# print(f"type of years_of_experience: {type(years_of_experience)}")
# print(f"type of learning_python: {type(learning_python)}")

total_working_days = 245
daily_images_processed = 120
print(f"images processed: {total_working_days*daily_images_processed}")
print(f"full_weeks:{total_working_days//7}")
print(f"leftover_days:{total_working_days%7}")
print(f"square of daily_images_processed: {daily_images_processed**2}")
