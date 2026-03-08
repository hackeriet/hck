import difflib
import os
import subprocess
import tempfile
from typing import Any

import click
from platformdirs import PlatformDirs

from hck import msg
from hck.exceptions import MissingFileError

from .dirs import get_state_dir


def diff_contents(
    content_old: str, content_new: str, filename_old: str | None = None, filename_new: str | None = None
) -> str:
    kwargs: dict[str, Any] = {
        "a": content_old.strip().split("\n"),
        "b": content_new.strip().split("\n"),
        "lineterm": "",
    }
    if filename_old is not None:
        kwargs["fromfile"] = filename_old
    if filename_new is not None:
        kwargs["tofile"] = filename_new

    diff = difflib.unified_diff(**kwargs)
    return "\n".join(diff)


def edit_file(filename: str):
    editor = os.environ.get("EDITOR", "vi")

    if os.path.isfile(filename):
        with open(filename, "rb") as f:
            current_data = f.read()
    else:
        current_data = b""

    TEMP_FILES_ROOT = os.path.join(get_state_dir(), "temp_files")
    if not os.path.isdir(TEMP_FILES_ROOT):
        os.makedirs(TEMP_FILES_ROOT)

    with tempfile.NamedTemporaryFile(dir=TEMP_FILES_ROOT, suffix=".tmp") as tmp:
        with open(tmp.name, "wb") as f:
            f.write(current_data)

        subprocess.call([editor, tmp.name])

        with open(tmp.name, "rb") as f:
            new_text = f.read()

        if new_text != current_data:
            click.echo(
                diff_contents(current_data.decode("utf-8"), new_text.decode("utf-8"), filename, filename), color=True
            )
            msg.change(f"Writing updated file: {filename}")
            with open(filename, "wb") as f:
                f.write(new_text)
