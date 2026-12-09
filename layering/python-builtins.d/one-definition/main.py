import sys; sys.path.insert(0, "src")
from bkz.strict.prelude import hook; hook.install()      # a .pth in the prelude's distribution would do this
import purelayer, rootlayer
print("fine:", purelayer.fine([1, 2]))
for f in (purelayer.cheat, purelayer.cheat2):
    try: f(); print(f.__name__, "-> ALLOWED")
    except PermissionError as e: print(f.__name__, "->", e)
print("root layer open:", rootlayer.read())
