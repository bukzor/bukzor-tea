def read() -> bool:
    return open("/etc/hostname").read().strip() != ""
