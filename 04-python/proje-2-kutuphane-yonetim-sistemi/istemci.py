import zmq
import json
import os

context=zmq.Context()
socket=context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

socket.send_json({"islem": "selam", "kim": "Seyma"})

cevap = socket.recv_json()
print("Sunucudan gelen cevap:", cevap)
