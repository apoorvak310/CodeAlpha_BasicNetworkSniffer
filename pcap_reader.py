from scapy.all import PcapReader, IP

with PcapReader("your_capture_file.pcap") as pcap_reader:
    for packet in pcap_reader:
        if IP in packet:
            ip_layer = packet[IP]
            print(f"{ip_layer.src} --> {ip_layer.dst}, protocol: {ip_layer.proto}")
