'''
客户端创建
'''
import socket
import time
#1.创建客户端
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#2.连接服务器IP和端口
server_ip_port=('127.0.0.1',8888)
client_socket.connect(server_ip_port)
#3.发送数据
client_socket.send('hello,服务器我是客户端1'.encode('utf-8'))

#4.等待接收数据
data=client_socket.recv(1024)
print(data.decode('utf-8'))

#5.关闭连接
client_socket.close()