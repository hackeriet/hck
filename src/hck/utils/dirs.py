import os
from pathlib import Path

import click
from platformdirs import PlatformDirs

from hck import msg

_PD = PlatformDirs("hck")


def get_state_dir():
    state_dir = _PD.user_state_dir
    if not os.path.isdir(state_dir):
        msg.change(f"Creating state dir {state_dir}...")
        # Some systems might not have the expected state parent dir in place
        _parent = Path(state_dir).resolve().parent
        if not os.path.isdir(_parent):
            os.mkdir(_parent, mode=0o700) 
        os.mkdir(state_dir, mode=0o700) 
    return state_dir
    

def get_config_dir():
    config_dir = _PD.user_config_dir
    if not os.path.isdir(config_dir):
        msg.change(f"Creating config dir {config_dir}...")
        os.mkdir(config_dir, mode=0o700) 
    return config_dir
    

def get_secrets_dir():
    secrets_dir = os.path.join(get_config_dir(), "secrets")
    if not os.path.isdir(secrets_dir):
        msg.change(f"Creating secrets dir {secrets_dir}...")
        os.mkdir(secrets_dir, mode=0o700) 
    return secrets_dir


def get_secret(name: str, return_path: bool = False):
    """
    If someone's feeling like diving into rabbit holes, it'd be nice to have hackerpass as a secondary passwords
    backend
    """
    path = os.path.join(get_secrets_dir(), name)
    if not os.path.isfile(path):
        edit = msg.prompt(f"Do you want to create and edit {path}? [y/N]", f"Secret \"{name}\" does not exist")
        if edit:
            from .edit import edit_file
            edit_file(path)
        else:
            raise MissingFileError

    if return_path:
        return path
    with open(path) as f:
        secret = f.read()
    return secret
