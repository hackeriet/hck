import subprocess

import click
from iterfzf import iterfzf

from .constants import HOSTS


@click.group(name="net")
def cli():
    pass


@cli.command
@click.argument("host", required=False)
def login(host: str):
    if not host:
        host = iterfzf(HOSTS)
    cfg = HOSTS[host]

    cmd = cfg.get_command()
    click.secho(f"SSHing to {host}...", fg="blue")
    subprocess.run(cmd.split(" "))
