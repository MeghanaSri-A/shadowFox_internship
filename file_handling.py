# 7. File Handling

import csv

data = [{"name":"A","marks":[80,90,70]},
        {"name":"B","marks":[60,75,85]}]

for d in data:
    total = sum(d["marks"])
    avg = total/len(d["marks"])
    d["total"] = total
    d["avg"] = avg

with open("students.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name","total","avg"])
    writer.writeheader()
    for d in data:
        writer.writerow({"name":d["name"],"total":d["total"],"avg":d["avg"]})
