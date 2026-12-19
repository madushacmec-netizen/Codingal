field1 = 120
field2 = 230
field3 = 560
field4 = 980
field5 = 329

total = field1 + field2 + field3 + field4 + field5

print("total:", total)
average = total / 5
print("average:", average)

price_per_kg = 15
earnings = total * price_per_kg
print("total earnings:", earnings)

bags = total // 25
print("total bags:", bags)

print("remaining kg:", total % 25)
last_year = 500
print("better than last year?:", total > last_year)
print("same as last year?:", total == last_year)
print("Atleast as good:", total >= last_year)
