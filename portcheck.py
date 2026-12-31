import socket
import ipaddress


def get_target():

    while True:
        ip = input("Enter target IPv4: ")

        try:
            ipaddress.IPv4Address(ip)
            break
        except ValueError:
            print("[!] Invalid IPv4 address. Try again.")

    while True:
        try:
            port = int(input("Enter target port: "))

            if 1 <= port <= 65535:
                break

            print("[!] Port must be between 1 and 65535.")

        except ValueError:
            print("[!] Please enter a numerical port.")

    return ip, port

def check_port(target, port):
    sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    result = sock.connect_ex((target, port))

    sock.close()

    return result