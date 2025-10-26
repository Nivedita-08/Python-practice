#A hospital has received 1193 packets.
# WAP to calculate how many dozen of packets and the extra packets hospital has received(1dozen=12 unit)

packets=eval(input("Enter the number of packets: "))
dozon=eval(input("Enter the number of packets in a dozon: "))

dozonOfPackets=packets//dozon
print("Dozon of packet hospital recieved ",dozonOfPackets)

extrapackets=dozonOfPackets%dozon
print("The extra packets hospital has recieved: ",extrapackets)