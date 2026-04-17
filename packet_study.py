from scapy.all import IP, TCP , Ether
# simulate create a packet 

pkt = Ether() / IP(dst="127.0.0.1") / TCP(dport=38412) / "UE-REG-REQ"

print("--- pkt summary ---")
print(pkt.summary())

print("\n --- packet detail structure ---")
pkt.show()