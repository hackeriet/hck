import os

import click
from iterfzf import iterfzf

from hck.utils.dirs import get_secrets_dir
from hck.utils.edit import edit_file

@click.group(
    name="edit",
    help="Edit various files. Will use $EDITOR to invoke editor. File is committed on exit if saved."
)
def cli():
    pass


@cli.command(
    help="Edit a named secret. Creates new secret if it does not exist from before. If called without "
    "arguments, you can select from a list of existing secrets."
)
@click.argument("secret_name", required=False)
def secret(secret_name):
    secrets_dir = get_secrets_dir()
    if not secret_name:
        secrets = os.listdir(secrets_dir)
        secret_name = iterfzf(secrets)
    edit_file(os.path.join(secrets_dir, secret_name))

