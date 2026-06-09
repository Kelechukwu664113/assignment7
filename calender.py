import calendar

year = int(input("Enter year: "))
month = input("Enter month (number or full name): ").strip()

months = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12
}

if month.isdigit():
    month_num = int(month)
else:
    month_num = months.get(month.lower())

if month_num and 1 <= month_num <= 12:
    print(calendar.month(year, month_num))
else:
    print("Invalid month.")