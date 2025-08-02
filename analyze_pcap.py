from scapy.all import rdpcap

packets = rdpcap('my_capture.pcap')
print(f"Total packets captured: {len(packets)}\n")

for i, packet in enumerate(packets, 1):
    print(f"Packet {i}: {packet.summary()}")
