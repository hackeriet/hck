import click

from hck.commands.net import cli as net_cli
from hck.commands.edit import cli as edit_cli


@click.group()
def cli():
    pass

cli.add_command(net_cli.cli)
cli.add_command(edit_cli.cli)

if __name__ == "__main__":
    cli()
