#!/usr/bin/python3

import paramiko

hostname = "bandit.labs.overthewire.org"
port = 2220

def main():
    password = "bandit0"
    banditnumber = -1

    commands = [
        "grep -oP '(?<=The password you are looking for is: )\\S+' readme",
        "cat < -",
        "cat spaces\\ in\\ this\\ filename",
        "cat inhere/...Hiding-From-You",
        "cat inhere/-file07",
        "cat inhere/maybehere07/.file2",
        "cat /./var/lib/dpkg/info/bandit7.password",
        "grep -oP \"(?<=millionth\t).*\" data.txt",
        "sort data.txt | uniq --unique",
        "grep -aoP '={2,} \\K[A-Za-z0-9]+' data.txt | tail -n1",
        "base64 -d data.txt | grep -oP \"(?<=The password is ).*\""
        ]
                

    for command in commands:
        banditnumber += 1
        username = "bandit" + str(banditnumber)

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        print(f"Connecting to {username}@{hostname}:{port}")

        try:
            client.connect(hostname, port=port, username=username, password=password)
            stdin, stdout, stderr = client.exec_command(command)

            output = stdout.read().decode().strip()
            print(output)
            password = output

        finally:
            client.close()
            

if __name__ == "__main__":
    main()    

