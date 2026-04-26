import socket
import subprocess

browser_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def browser(args: list, path=browser_path):
    subprocess.Popen([path] + args)


def find_free_port(fixed=None, start_port=10000):
    if fixed is not None:
        return fixed
    # 65535 是端口的上限
    for port in range(start_port, 65536):
        with socket.socket() as s:
            # 如果连接失败（!= 0），说明端口没被占用，可以用
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
    raise OSError("大哥，这电脑没端口能用了！")


def start():
    # 寻找可用端口
    port = find_free_port()

    # 给 Edge 大哥传话
    browser([f"--app=http://127.0.0.1:{port}"])


if __name__ == "__main__":
    start()
