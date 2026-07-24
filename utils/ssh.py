import paramiko

HOST = "192.168.8.136"
USERNAME = "master"
PASSWORD = "Gunal-k8m@123"

def run(command):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    ssh.connect(
        HOST,
        username=USERNAME,
        password=PASSWORD
    )

    stdin, stdout, stderr = ssh.exec_command(command)

    output = stdout.read().decode()
    error = stderr.read().decode()

    ssh.close()

    if error:
        return error

    return output