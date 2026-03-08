from enum import Enum

from pydantic import BaseModel

from hck.exceptions import MissingFileError
from hck.utils.dirs import get_secret


class SwitchHost(BaseModel):
    class Kex(str, Enum):
        DHGE_SHA1 = "diffie-hellman-group-exchange-sha1"
        DHG1_SHA1 = "diffie-hellman-group1-sha1"

    class Cipher(str, Enum):
        AES128_CBC = "aes128-cbc"

    class HostKeyAlgo(str, Enum):
        RSA = "ssh-rsa"

    host: str
    user: str = "nettlaug"
    pw_file: str
    kex: Kex | None = None
    cipher: Cipher | None = None
    host_key_algo: HostKeyAlgo | None = None

    def get_command(self):
        args = []
        try:
            secret_path = get_secret(self.pw_file, return_path=True)
        except MissingFileError:
            msg.error(f"Password file (\"{cfg.pw_file}\") is missing, cannot continue")
            return None


        if self.kex:
            args.append(f"-oKexAlgorithms={self.kex.value}")
        if self.cipher:
            args.append(f"-c{self.cipher.value}")
        if self.host_key_algo:
            args.append(f"-oHostKeyAlgorithms={self.host_key_algo.value}")
        args_str = " ".join(args)
        command = f"ssh {args_str} {self.user}@{self.host}"
        if self.pw_file:
            command = f"sshpass -f {secret_path} {command}"
        return command
