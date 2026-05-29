squares = [x**2 for x in range(1, 31) if x**2 <= 30]
first_five = squares[:5]
last_five = squares[-5:]
print("First 5 square numbers between 1 and 30:", first_five)
print("Last 5 square numbers between 1 and 30:", last_five)