from scapy.all import sniff, wrpcap

# Number of packets to capture (change as needed)
PACKET_COUNT = 50

print(f"Capturing {PACKET_COUNT} packets. Please wait...")

# Capture packets (requires admin rights)
packets = sniff(count=PACKET_COUNT)

# Save packets to a PCAP file in the same directory as your script
pcap_filename = "my_capture.pcap"
wrpcap(pcap_filename, packets)

print(f"Done! Saved {PACKET_COUNT} packets to {pcap_filename}")
