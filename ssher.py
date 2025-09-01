import click
from paramiko.client import SSHClient
from paramiko import AutoAddPolicy
from paramiko.ssh_exception import AuthenticationException
import threading
from math import floor

@click.command()
@click.option("--user", help="The user name of server")
@click.option("--user-file", help="The file containing list of possible user names")
@click.option("--password", help="The password to test")
@click.option("--password-file", help="The list of passwords to test against")
@click.option("--show-only-success", help="Displays only the valid credentials if found", default=False)
@click.option("--threads", default=12, help="Amount of threads to use. Default 12")
@click.argument("host")
def start_bruteforce(user, user_file, password, password_file, host, show_only_success, threads):
    if threads > 10:
        click.echo("SSH MAX UNAUTHENTICATED CONNECTIONS EXCEEDED. EXPECT SERVICE TO DEGRADE")
    if user is not None and password is not None:
        connect_ssh(user, password, host)
    elif user is not None and password_file is not None:
        passwds = []
        with open(password_file, 'r+') as passwd_file:
            passwds = passwd_file.readlines()
        PASSWD_LEN = len(passwds)
        print("Length of password file: ", division)

def connect_ssh(username, password, host, show_only_success):
    client = SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(AutoAddPolicy())
    try:
        if not show_only_success:
            click.echo()(f"Trying combination: {username} - {password}")
        client.connect(hostname=host, username=username, password=password)
        click.echo(f"Possible username - password found: {username} - {password}")
    except AuthenticationException:
        pass

if __name__ == "__main__":
    start_bruteforce()

