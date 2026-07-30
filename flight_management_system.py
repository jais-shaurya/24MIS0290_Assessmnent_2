#{Flight_Number : [Destination, Departure_Time, Delay(in minutes)]}
#
flights = {1 : ['New Delhi','08:50',45],
          2 : ['Banglore','09:15',15],
          3 : ['Mumbai','12:35',65],
          4 : ['Kolkata','23:05',10],
          5 : ['Chennai','15:05',0]
          }
longest_delay = 0
average_delay = 0
for key,my_flights in flights.items():
    if(my_flights[-1] != 0):
        longest_delay = max(longest_delay,my_flights[-1])
        average_delay += my_flights[-1]
        print("Delay of flight", key, ": ",my_flights[-1], " (in mins)")

print("Longest Delay is: ",longest_delay,"(in mins)")
print("Average Delay is: ",average_delay,"(in mins)")

for key,my_flights in flights.items():
    if(my_flights[-1] > 60):
        print("Flights with more than 60 mins delay: ", key," with delay of",my_flights[-1])
