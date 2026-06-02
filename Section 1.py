#question1
vehicle_count = 10 
if vehicle_count > 5:
    print('Heavy')
else: print('Light')
#question2

lane_counts = {'North': 12, 'South': 5} 
print(lane_counts['South'])

#question3
# A) for lane in lanes: print(lane)

#question4
# B) New key pe automatically 0 se start karta hai

#quetion5
def green_time(count): return 10 + count * 2
print(green_time(5))

#question6
# B) Jab exact fixed values check karni hon jaise 'RED', 'GREEN'

#question7
lanes = ['North', 'South', 'East', 'West'] 
print(len(lanes))

#question8
# B) while — condition pe depend, for — fixed iterations

#question9
lane_name = 'North'
if lane_name == "North":
    print('Found!')
# C) = instead of == use kiya hai condition mein

#question10
vehicle_counts = {'North':8, 'East':20, 'South':3, 'West':11} 
busiest = max(vehicle_counts, key=vehicle_counts.get) 
print(busiest)
# C) East