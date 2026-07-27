'''
服务器创建流程
1.创建服务器的socket
2.绑定ip地址和端口号
3.设置监听模式 允许多少用户端连接
4.等待客户端连接
5.等待客户端发送数据
'''
import socket
#1.创建服务器的socket
#socket.AF_INET 使用ipv4   socker.AF_INET6 使用ipv5
#SOCK_STREAM 使用tcp  SOCK_DGRAM 使用udp
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#2.绑定ip地址和端口号
server_ip_port=('127.0.0.1',8888)
server_socket.bind(server_ip_port)

#3.设置监听模式 允许多少用户端连接
server_socket.listen(5)
print('服务器启动....')

try:
    while True:
        #4.等待客户端连接
        #conn 一个新的socket对象 专门用于与当前连接的客户端数据通信
        #client_addr 当前连接客户端地址是个元组
        conn,client_addr=server_socket.accept()

        #5.等待客户端发数据
        data=conn.recv(1024)
        print(data.decode('utf-8'))

        #6.响应客户端 给客户端发消息
        conn.send('hello,客户端我是服务器'.encode('utf-8'))

        #7.关闭连接
        conn.close()
finally:
    server_socket.close()

#1.一定要运行服务端在运行客户端
#2.服务器是串行处理 导致其他客户端响应不及时
