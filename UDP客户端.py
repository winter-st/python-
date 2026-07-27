'''
UDP客户端流程
1.创建socket
2.给服务器发数据

'''
import socket
#1.创建socket
c_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

#2.给服务器发送数据
for date in [b'apple',b'banana',b'coco']:
    c_socket.sendto(date,('127.0.0.1',8080))

    data,addr=c_socket.recvfrom(1024)
    print(data.decode('utf-8'))

#3.关闭连接
c_socket.close()
