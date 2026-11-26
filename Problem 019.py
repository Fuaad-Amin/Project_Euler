# This was another brute force method. Although I do wish I considered using more modular arithmetic to eliminate more options.

days_per_month = [31,28,31,30,31,30,31,31,30,31,30,31]
days_per_month_leap_year = [31,29,31,30,31,30,31,31,30,31,30,31]

current_year = 1900
current_month = 0
current_day = 6

sundays_count = 0

while current_year < 2001:
    if current_year >= 1901 and current_day == 0:
        sundays_count += 1

    leap = current_year % 400 == 0 or (
        current_year % 4 == 0 and current_year % 100 != 0)

    months = days_per_month_leap_year if leap else days_per_month

    current_day += 7

    if current_day >= months[current_month]:
        current_day -= months[current_month]
        current_month += 1

        if current_month == 12:
            current_month = 0
            current_year += 1
    print(current_month,current_day,current_year)
print(sundays_count)