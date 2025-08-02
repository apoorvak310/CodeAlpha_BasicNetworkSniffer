from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

# Capture 10 packets from the default interface
sniff(prn=packet_callback, count=10)
