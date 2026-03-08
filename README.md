# hck

A small CLI to improve hacking

## setup

``` bash
# Install uv
uv sync
ln -s .venv/bin/hck ~/.local/bin
```

## use
``` bash
$ hck [arguments]
```

## commands

### net

network management utils

**`login`**

Log into network devices.

Format: `hck net login <host>`

`<host>` is optional, you'll get a list of configured devices if empty.

## edit

**`secret`**

Edit a named secret file.

Format: `hck edit secret <name>`

`<name>` is optional, you'll get a list of avilable secrets if empty.
