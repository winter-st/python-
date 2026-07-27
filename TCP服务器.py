'''
1.创建服务端的socket
2.绑定IP地址和端口号
3.设置监听模式 允许多少用户端连接
4.等待客户端连接
5.等待客户端发送数据

'''
import socket

from pyodbc import connect

#1.创建客户端的socket
#socket(family,type)
#family:网络地址类型 AF_INET代表ipv4 AN_INET6代表ipv6
#type:  'socket类型  SOCK_STREAM:TCP  SOCK_DGRAM:UDP'
server_sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#2.绑定IP地址和端口号
#bind((ip,port)) 参数是元组
server_ip_port=('127.0.0.1',8888)
server_sock.bind(server_ip_port)

#3.设置监听模式 允许多少用户端连接
server_sock.listen(3)
print('服务器启动....')

try:
    while True:
        #4.等待客户端连接
        #返回值1 一个新的socket对象 专门用于与当前连接的客户端数据通信
        #返回值2 客户端元组
        conn,client =server_sock.accept()

        #5.等待客户端发送数据
        date=conn.recv(1024)
        print(date.decode('utf-8'))

        #6.给客户端发送数据
        conn.send('hello'.encode('utf-8'))
        conn.close()
except Exception as e:
    pass
finally:
    server_sock.close()