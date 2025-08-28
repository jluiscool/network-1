from scapy.all import *

pkts = rdpcap("intro-wireshark-trace1.pcap")

pkt = pkts[1]

# Do checks on what types are in the packet
eth = Ether in pkt
print(eth)

#gets the first layer in a layered packet
layer = pkt.getlayer(0)
print(layer)

# or, there's a variable within the pkt structure indicating the name of the type
exp = pkt.name
print (exp)

#lists all available protocols
# ls()

ls(Ether)

hexdump(pkt)

# pkt.dst = "11:22:33:44:55:66"

# pkt.src = "22:22:22:22:22:22"

pkt.show()

for pkt in pkts:
    print(pkt)
    eth = Ether in pkt
    if eth:
        pkt.src = "11:11:11:11:11:11"
        pkt.dst = "22:22:22:22:22:22"
    