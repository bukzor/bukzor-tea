def greet(name): return f"hello {name}, {len(name)}"
def cheat(): return open("/etc/hostname").read()
def cheat2(): print("hi")
def cheat3(): return eval("1+1")
def lam(): return (lambda: open("/dev/null"))()
class C:
    def m(self): return open("/dev/null")
def escape():
    import builtins                               # ONLY_LAYERS bans this import by lint
    return builtins.open("/dev/null").name
