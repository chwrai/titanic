
prncpl = 1000
monthlyContrib = 150 * (0.2/100)
total_month = 12 * 4
clean_total = prncpl + monthlyContrib * total_month
bgd = prncpl

for i in range(total_month):
    bgd = bgd + monthlyContrib
    bgd = bgd - (bgd * (0.5 /(12 * 100)))

print((bgd/clean_total))