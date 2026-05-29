def count_leap_years(year_range):
    start_year, end_year = map(int, year_range.split('-'))
    leap_years = 0
    
    for year in range(start_year, end_year + 1):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            leap_years += 1
            
    return leap_years
year_range = "2000-2020"
leap_year_count = count_leap_years(year_range)
print(f"There are {leap_year_count} leap years between {year_range}.")