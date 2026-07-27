'''
1.创建客户端的socket
2.连接服务器ip和端口




'''
import socket
#1.创建客户端的socket
client_sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#2.连接服务器的IP和端口
server_ip_port=('127.0.0.1',8888)
client_sock.connect(server_ip_port)

#3.发送数据
client_sock.send('hello'.encode('utf-8'))

#4.接收数据
date=client_sock.recv(1024)
print(date.decode('utf-8'))

#5.关闭套接字 释放资源
client_sock.close()
