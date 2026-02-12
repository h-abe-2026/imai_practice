from google.protobuf.json_format import MessageToDict
import json
import socket


IP = "192.168.11.49"
PORT = 9980


serv_address = (IP, PORT)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


default_posture = {
   "Waist_Y": 0,
   "RShoulder_P": -900,
   "RElbow_P": 0,
   "LShoulder_P": 900,
   "LElbow_P": 0,
   "Head_Y": 0,
   "Head_P": 0,
   "Head_R": 0
}


pos = default_posture.copy()


message = json.dumps(pos)
sock.sendto(message.encode("utf-8"), serv_address)
