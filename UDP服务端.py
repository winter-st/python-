'''
UDP 服务端创建流程
    1.创建一个基于UDP的socket对象
    2.绑定ip地址和端口
    #3.接受数据(返回数据内容和客户端地址)
    #4.响应客户端
'''
#1.创建一个基于UDP的socket对象
import socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

#2.绑定ip地址和端口
server_socket.bind(("127.0.0.1",8080))
print('UDP 服务端已启动，等待消息...')
try:
    while True:
        #3.接受数据(返回数据内容和客户端地址)
        # recvfrom(1024)声明本次调用最多准备接受多少字节数据 recvfrom()默认使用系统最大值
        #实际行为：
            #如果收到的数据<=1024 正常接收
            #如果>1024 截取前面1024字节 多余的丢弃 并且不触发任何错误提示
        #data 接收到的数据
        #addr 客户端的ip和端口 是个元组
        data,addr=server_socket.recvfrom(1024)
        print(f'来自{addr}的数据：{data.decode("utf-8")}')

        #4.响应客户端
        server_socket.sendto(f'hello 客户端，{addr}'.encode('utf-8'),addr)

finally:
    server_socket.close()