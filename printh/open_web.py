import subprocess


def open_web(path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", args=[]):
    subprocess.Popen([path] + args)


if __name__ == "__main__":
    open_web()
