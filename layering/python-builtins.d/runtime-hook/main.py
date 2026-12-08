import sys; sys.path.insert(0, "layers")
import hook; hook.install(lambda name: name.split(".")[0] == "purelayer")
import purelayer, rootlayer
print("greet:", purelayer.greet("sam"))
for f in (purelayer.cheat, purelayer.cheat2, purelayer.cheat3, purelayer.lam, purelayer.C().m):
    try: f(); print(f.__name__, "-> ALLOWED")
    except PermissionError as e: print(f.__name__, "->", e)
print("root layer open:", rootlayer.read())
print("main's own open:", open("/dev/null").name)
print("escape via import builtins:", purelayer.escape())
