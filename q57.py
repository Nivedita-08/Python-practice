#display calender

import calendar
year = int(input("Enter the year : "))
month = int(input("Enter the month : "))

cal = calendar.month(year, month)
print(f"Calendar for {calendar.month_name[month]} {year}: ")
print(cal)