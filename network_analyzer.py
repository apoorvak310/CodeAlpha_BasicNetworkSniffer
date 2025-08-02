from scapy.all import sniff, IP, TCP, UDP

def analyze_packet(packet):
    if IP in packet:
        ip_layer = packet[IP]
        proto = "OTHER"
        sport = dport = None
        if packet.haslayer(TCP):
            proto = "TCP"
            sport = packet[TCP].sport
            dport = packet[TCP].dport
        elif packet.haslayer(UDP):
            proto = "UDP"
            sport = packet[UDP].sport
            dport = packet[UDP].dport
        print(f"{proto}: {ip_layer.src}:{sport} --> {ip_layer.dst}:{dport}")
        # For further detail, uncomment below:
        # print(packet.show())
        
print("Starting live traffic analysis. Press Ctrl+C to stop.")
sniff(prn=analyze_packet, store=False, filter="ip")
