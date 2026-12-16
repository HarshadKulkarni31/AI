rooms={"A" : "Dirty", "B" : "Dirty"}
location = "A"  #initial location of vacuum cleaner
cleaned = 0

for step in range(1,5):
    status=rooms[location]
    if status=="Dirty":
        action= "SUCK"
        rooms[location]="Clean"
        cleaned +=1
    elif location=="A":
        action="RIGHT"
        location="B"
    else:
        action="LEFT"
        location="A"
    print("Step",step,"- Action:",action)
print("Final rooms:",rooms)
print("Rooms cleaned:",cleaned)