from scapy.all import *

pkts = rdpcap("intro-wireshark-trace1.pcap")

pkt = pkts[1]

print(pkt)