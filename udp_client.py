#!/usr/bin/env python3
import socket

target_host = "127.0.0.1"
target_port = 9997

#1 Create socket obj
#SOCK_DGRAM = UDP (connectionless datagrams)
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

#2 Send data
#sendto() and pass address directly since UDP
#Do not call client.connect() first
client.sendto(b"AAABBBCCC", (target_host, target_port))

#3 Recieve data
#recvfrom() returns data and remote address
data, addr = client.recvfrom(4096)

print(data.decode())
client.close