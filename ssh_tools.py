import paramiko
import time

HOST = "192.168.8.136"
USERNAME = "master"
PASSWORD = "Gunal-k8m@123"

ssh = None


def get_connection():
    global ssh

    if ssh is None or not ssh.get_transport() or not ssh.get_transport().is_active():
        print("Connecting to SSH...")

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        ssh.connect(
            HOST,
            username=USERNAME,
            password=PASSWORD
        )

        print("SSH Connected")

    return ssh


def run(command):
    start = time.time()

    print("Getting SSH connection...")
    client = get_connection()
    print(f"SSH connection ready ({time.time() - start:.2f}s)")

    t = time.time()
    print(f"Executing command: {command}")
    stdin, stdout, stderr = client.exec_command(command)
    print(f"Command sent ({time.time() - t:.2f}s)")

    t = time.time()
    print("Waiting for command to finish...")
    stdout.channel.recv_exit_status()
    print(f"Command finished ({time.time() - t:.2f}s)")

    t = time.time()
    print("Reading output...")
    output = stdout.read().decode()
    error = stderr.read().decode()
    print(f"Output received ({time.time() - t:.2f}s)")

    print(f"Total SSH Time: {time.time() - start:.2f}s")

    if error.strip():
        return error

    return output


def close():
    global ssh

    if ssh:
        ssh.close()
        ssh = None
        print("SSH Connection Closed")