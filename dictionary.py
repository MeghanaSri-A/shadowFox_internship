# 6. Dictionary

friends = ["Adi", "Ram", "Sita", "John", "Alex"]
tuples = [(name, len(name)) for name in friends]
print(tuples)

your = {"Hotel":1200,"Food":800,"Transport":500,"Attractions":300,"Misc":200}
partner = {"Hotel":1000,"Food":900,"Transport":600,"Attractions":400,"Misc":150}

print("Your total:", sum(your.values()))
print("Partner total:", sum(partner.values()))

for key in your:
    diff = abs(your[key]-partner[key])
    print(key, diff)
