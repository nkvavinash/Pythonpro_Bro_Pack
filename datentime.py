import datetime

date=   datetime.date.today()
time=   datetime.datetime.now().time()
print(f"Today's date is: {datetime.date.today()}")
print(f"Current time is: {time}")
print(f"Formatted Date: {date.strftime('%d-%m-%Y')}")
print(f"Formatted Time: {time.strftime('%H:%M:%S')}")   
print(f"Year: {date.year}, Month: {date.month}, Day: {date.day}")
print(f"Hour: {time.hour}, Minute: {time.minute}, Second: {time.second}")
print("This is date and time module in python")
# Create a specific date
specific_date = datetime.date(2023, 12, 25)
print(f"Specific Date: {specific_date}")
# Create a specific time
specific_time = datetime.time(15, 30, 45)
print(f"Specific Time: {specific_time}")
# Date arithmetic
tomorrow = date + datetime.timedelta(days=1)
print(f"Tomorrow's date: {tomorrow}")
yesterday = date - datetime.timedelta(days=1)
print(f"Yesterday's date: {yesterday}")
# Time arithmetic       
# Note: Time arithmetic is more complex due to the lack of direct support in the datetime module.
# You typically work with datetime objects for such operations.
current_datetime = datetime.datetime.now()
one_hour_later = current_datetime + datetime.timedelta(hours=1)
print(f"One hour later: {one_hour_later.time()}")
one_hour_earlier = current_datetime - datetime.timedelta(hours=1)    





