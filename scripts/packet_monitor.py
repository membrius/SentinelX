from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

print("Monitoring network traffic...")

sniff(prn=packet_callback, count=20)