from .models import SwitchHost


HOSTS = {
    "pit": SwitchHost(
        host="10.10.32.2",
        pw_file="sw-pw-nettlaug",
        kex=SwitchHost.Kex.DHGE_SHA1,
        cipher=SwitchHost.Cipher.AES128_CBC,
        host_key_algo=SwitchHost.HostKeyAlgo.RSA
    ),
    "haus-core2": SwitchHost(
        host="10.10.32.11",
        pw_file="sw-pw-nettlaug",
        kex=SwitchHost.Kex.DHG1_SHA1,
        cipher=SwitchHost.Cipher.AES128_CBC,
        host_key_algo=SwitchHost.HostKeyAlgo.RSA
    ),

}
