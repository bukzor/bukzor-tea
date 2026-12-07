"""A package's parts, each a function or method, and what each names."""

import ast
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass

type Function = ast.FunctionDef | ast.AsyncFunctionDef


@dataclass(frozen=True)
class Part:
    """A function or method: the unit scored.

    `qualname` is `module.function` or `module.Class.method`, where `module` is
    the module's path in the package, dotted, without `.py`. A nested function
    or lambda belongs to the part that encloses it.

    `names` holds the qualnames of the package's definitions (functions,
    methods, classes, type aliases, module-level names) that it names, resolved
    by scope: a parameter or local shadows a definition of the same name;
    `self.f` resolves to the method or attribute `f` of its class; an import
    from within the package, absolute or relative, and a re-export, resolve to
    the definition. A name the syntax cannot resolve (an attribute of a value of
    unknown type, a name from outside the package) is left out. A part does not
    name itself.
    """

    qualname: str
    node: Function
    names: frozenset[str]


def parts(package: str, sources: Mapping[str, str]) -> list[Part]:
    """The parts of a package, in source order of modules sorted by path.

    `package` is the package's import name (`tea`); `sources` maps each module's
    path relative to the package root (`pump.py`, `sub/x.py`) to its source.
    """
    trees = {
        path.removesuffix(".py").replace("/", "."): ast.parse(sources[path])
        for path in sorted(sources)
    }
    known = _Package.of(package, trees)
    return [
        Part(qualname, node, frozenset(known.names(module, node, cls)) - {qualname})
        for module, tree in trees.items()
        for qualname, node, cls in _functions(module, tree.body, None)
    ]


@dataclass(frozen=True)
class _Local:
    """A parameter, a local, or a name from outside the package: unresolved."""


@dataclass(frozen=True)
class _Definition:
    qualname: str


@dataclass(frozen=True)
class _Module:
    """A module or package of the package, by its dotted path: `""` the root."""

    name: str


@dataclass(frozen=True)
class _Imported:
    """`name` as the module `module` binds it, or else its submodule `name`."""

    module: str
    name: str


@dataclass(frozen=True)
class _Instance:
    """`self`, in a method of the class `cls`."""

    cls: str


@dataclass(frozen=True)
class _Super:
    """`super()`, in a method of the class `cls`."""

    cls: str


type _Bound = _Local | _Definition | _Module | _Imported | _Instance | _Super
type _Resolved = _Definition | _Module | _Instance | _Super


@dataclass(frozen=True)
class _Scope:
    """A function's, lambda's or comprehension's names; or a class body's,
    which the functions nested in it do not see."""

    bound: Mapping[str, _Bound]
    is_class: bool = False


type _Scopes = tuple[_Scope, ...]


@dataclass(frozen=True)
class _Class:
    module: str
    members: frozenset[str]
    bases: tuple[ast.expr, ...]
    type_parameters: frozenset[str]


@dataclass(frozen=True)
class _Package:
    """What each module binds at its top level, and each class's members."""

    name: str
    namespaces: Mapping[str, Mapping[str, _Bound]]
    classes: Mapping[str, _Class]

    @classmethod
    def of(cls, package: str, trees: Mapping[str, ast.Module]) -> _Package:
        return cls(
            package,
            {
                module: _scope(package, module, tree.body, defines=True)
                for module, tree in trees.items()
            },
            {
                qualname: _Class(
                    module,
                    _members(node),
                    tuple(node.bases),
                    frozenset(_type_parameters(node)),
                )
                for module, tree in trees.items()
                for qualname, node in _classes(module, tree.body)
            },
        )

    def names(self, module: str, node: Function, cls: str | None) -> Iterator[str]:
        """What a top-level function, or a method of the class `cls`, names."""
        if cls is None:
            return _Namer(self, module, None).function(node, (), {})
        else:
            outer = _locals(self.classes[cls].type_parameters)
            receiver = _receiver(node)
            first = {receiver: _Instance(cls)} if receiver else {}
            return _Namer(self, module, cls).function(node, (outer,), first)

    def namespace(self, module: str) -> Mapping[str, _Bound] | None:
        for key in (module, _join(module, "__init__")):
            if key in self.namespaces:
                return self.namespaces[key]
        return None

    def is_module(self, name: str) -> bool:
        return name == "" or any(
            key == name or key.startswith(f"{name}.") for key in self.namespaces
        )

    def resolve(
        self, bound: _Bound | None, seen: frozenset[_Imported]
    ) -> _Resolved | None:
        match bound:
            case _Imported(module, name) if bound not in seen:
                namespace = self.namespace(module)
                if namespace is not None and name in namespace:
                    return self.resolve(namespace[name], seen | {bound})
                elif self.is_module(_join(module, name)):
                    return _Module(_join(module, name))
                else:
                    return None
            case _Imported() | _Local() | None:
                return None
            case _:
                return bound

    def attribute(self, base: _Resolved | None, name: str) -> _Resolved | None:
        match base:
            case _Module(module):
                return self.resolve(_Imported(module, name), frozenset())
            case _Definition(cls) | _Instance(cls) if cls in self.classes:
                return self.member(cls, name, frozenset())
            case _Super(cls):
                found = (self.member(b, name, frozenset()) for b in self.bases(cls))
                return next((m for m in found if m), None)
            case _:
                return None

    def member(self, cls: str, name: str, seen: frozenset[str]) -> _Resolved | None:
        """`name` on the class `cls`: its own member, else its bases', in order."""
        if name in self.classes[cls].members:
            return _Definition(f"{cls}.{name}")
        else:
            found = (
                self.member(base, name, seen | {cls})
                for base in self.bases(cls)
                if base not in seen
            )
            return next((m for m in found if m), None)

    def bases(self, cls: str) -> Iterator[str]:
        """The bases of the class `cls` that are classes of the package."""
        known = self.classes[cls]
        namer = _Namer(self, known.module, None)
        for base in known.bases:
            expr = base.value if isinstance(base, ast.Subscript) else base
            match namer.resolve(expr, ()):
                case _Definition(qualname) if qualname in self.classes:
                    yield qualname
                case _:
                    pass


@dataclass(frozen=True)
class _Namer:
    """The definitions named by code of the module `module`, in a method of the
    class `cls` if any."""

    package: _Package
    module: str
    cls: str | None

    def names(self, node: ast.AST, scopes: _Scopes) -> Iterator[str]:
        match node:
            case ast.FunctionDef() | ast.AsyncFunctionDef():
                yield from self.function(node, scopes, {})
            case ast.Lambda(args=args, body=body):
                yield from self.each(_defaults(args), scopes)
                yield from self.names(body, (*scopes, _locals(_parameters(args))))
            case ast.ListComp(elt=elt, generators=generators):
                yield from self.comprehension(generators, (elt,), scopes)
            case ast.SetComp(elt=elt, generators=generators):
                yield from self.comprehension(generators, (elt,), scopes)
            case ast.GeneratorExp(elt=elt, generators=generators):
                yield from self.comprehension(generators, (elt,), scopes)
            case ast.DictComp(key=key, value=value, generators=generators):
                yield from self.comprehension(generators, (key, value), scopes)
            case ast.ClassDef():
                yield from self.each((*node.decorator_list, *node.bases), scopes)
                yield from self.each(node.keywords, scopes)
                inner = (*scopes, _locals(_type_parameters(node)))
                body = self.locals(node.body)
                yield from self.each(node.body, (*inner, _Scope(body, is_class=True)))
            case ast.Name() | ast.Attribute():
                match self.resolve(node, scopes):
                    case _Definition(qualname):
                        yield qualname
                    case _:
                        pass
                if isinstance(node, ast.Attribute):
                    yield from self.names(node.value, scopes)
            case _:
                yield from self.each(ast.iter_child_nodes(node), scopes)

    def each(self, nodes: Iterable[ast.AST], scopes: _Scopes) -> Iterator[str]:
        for node in nodes:
            yield from self.names(node, scopes)

    def function(
        self, node: Function, scopes: _Scopes, first: Mapping[str, _Bound]
    ) -> Iterator[str]:
        """Its decorators and defaults, in the scope that encloses it; its
        annotations, where its type parameters are bound too; its body, where
        its parameters and locals are bound too."""
        yield from self.each((*node.decorator_list, *_defaults(node.args)), scopes)
        typed = (*scopes, _locals(_type_parameters(node)))
        yield from self.each(_annotations(node), typed)
        bound: dict[str, _Bound] = {name: _Local() for name in _parameters(node.args)}
        bound |= first
        bound |= self.locals(node.body)
        yield from self.each(node.body, (*typed, _Scope(bound)))

    def comprehension(
        self,
        generators: list[ast.comprehension],
        results: Iterable[ast.expr],
        scopes: _Scopes,
    ) -> Iterator[str]:
        """The first iterable is evaluated in the scope that encloses it; the
        rest, where its targets are bound."""
        targets = {
            n.id
            for g in generators
            for n in ast.walk(g.target)
            if isinstance(n, ast.Name)
        }
        inner = (*scopes, _locals(targets))
        yield from self.names(generators[0].iter, scopes)
        yield from self.each((g.iter for g in generators[1:]), inner)
        yield from self.each((i for g in generators for i in g.ifs), inner)
        yield from self.each(results, inner)

    def locals(self, body: Iterable[ast.stmt]) -> dict[str, _Bound]:
        return _scope(self.package.name, self.module, body, defines=False)

    def resolve(self, expr: ast.expr, scopes: _Scopes) -> _Resolved | None:
        match expr:
            case ast.Name(id=name):
                return self.package.resolve(self.lookup(name, scopes), frozenset())
            case ast.Attribute(value=value, attr=attr):
                return self.package.attribute(self.resolve(value, scopes), attr)
            case ast.Call(func=ast.Name(id="super"), args=[]) if (
                self.cls and self.lookup("super", scopes) is None
            ):
                return _Super(self.cls)
            case _:
                return None

    def lookup(self, name: str, scopes: _Scopes) -> _Bound | None:
        """Python's rule: the innermost scope that binds it, but a class body
        only from code directly in it; else the module."""
        for depth, scope in enumerate(reversed(scopes)):
            if name in scope.bound and (depth == 0 or not scope.is_class):
                return scope.bound[name]
        return self.package.namespaces[self.module].get(name)


def _join(*names: str) -> str:
    return ".".join(name for name in names if name)


def _locals(names: Iterable[str]) -> _Scope:
    return _Scope({name: _Local() for name in names})


_NESTED_SCOPES = (
    ast.FunctionDef,
    ast.AsyncFunctionDef,
    ast.ClassDef,
    ast.Lambda,
    ast.ListComp,
    ast.SetComp,
    ast.DictComp,
    ast.GeneratorExp,
)


def _own_nodes(nodes: Iterable[ast.AST]) -> Iterator[ast.AST]:
    """The nodes of a scope's code, and each nested scope's node, but not what
    is inside it."""
    for node in nodes:
        yield node
        if not isinstance(node, _NESTED_SCOPES):
            yield from _own_nodes(ast.iter_child_nodes(node))


def _scope(
    package: str,
    module: str,
    body: Iterable[ast.stmt],
    defines: bool,
) -> dict[str, _Bound]:
    """What a scope's code binds: each import to what it imports; any other
    name to its definition in `module` if the scope `defines` (a module's top
    level), else to a local; a name declared `global` or `nonlocal` not at
    all."""
    bound: dict[str, _Bound] = {}
    declared: set[str] = set()
    for node in _own_nodes(body):
        match node:
            case ast.Import() | ast.ImportFrom():
                bound |= _imports(package, module, node)
            case ast.Global(names=names) | ast.Nonlocal(names=names):
                declared |= set(names)
            case _:
                bound |= {
                    name: _Definition(_join(module, name)) if defines else _Local()
                    for name in _binds(node)
                }
    return {name: b for name, b in bound.items() if name not in declared}


def _binds(node: ast.AST) -> Iterator[str]:
    match node:
        case ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name):
            yield name
        case ast.ClassDef(name=name):
            yield name
        case ast.Name(id=name, ctx=ast.Store() | ast.Del()):
            yield name
        case ast.ExceptHandler(name=str(name)) | ast.MatchAs(name=str(name)):
            yield name
        case ast.MatchStar(name=str(name)) | ast.MatchMapping(rest=str(name)):
            yield name
        case _:
            pass


def _imports(
    package: str, module: str, node: ast.Import | ast.ImportFrom
) -> dict[str, _Bound]:
    match node:
        case ast.Import(names=aliases):
            return dict(_import(package, alias) for alias in aliases)
        case ast.ImportFrom(module=source, names=aliases, level=level):
            if level:
                base = module.split(".")[:-level]
                origin = _join(*base, source or "")
            else:
                origin = _internal(package, source or "")
            return {
                alias.asname or alias.name: (
                    _Local() if origin is None else _Imported(origin, alias.name)
                )
                for alias in aliases
                if alias.name != "*"
            }


def _import(package: str, alias: ast.alias) -> tuple[str, _Bound]:
    if alias.asname:
        origin = _internal(package, alias.name)
        return alias.asname, _Local() if origin is None else _Module(origin)
    else:
        head = alias.name.partition(".")[0]
        return head, _Module("") if head == package else _Local()


def _internal(package: str, dotted: str) -> str | None:
    """A module's path in the package, if it is of the package."""
    if dotted == package:
        return ""
    elif dotted.startswith(f"{package}."):
        return dotted.removeprefix(f"{package}.")
    else:
        return None


def _functions(
    prefix: str, body: Iterable[ast.stmt], cls: str | None
) -> Iterator[tuple[str, Function, str | None]]:
    """Each function of a module, and each method of its classes, nested
    included: qualname, node, and its class."""
    for node in _own_nodes(body):
        match node:
            case ast.FunctionDef() | ast.AsyncFunctionDef():
                yield _join(prefix, node.name), node, cls
            case ast.ClassDef():
                qualname = _join(prefix, node.name)
                yield from _functions(qualname, node.body, qualname)
            case _:
                pass


def _classes(
    prefix: str, body: Iterable[ast.stmt]
) -> Iterator[tuple[str, ast.ClassDef]]:
    for node in _own_nodes(body):
        if isinstance(node, ast.ClassDef):
            qualname = _join(prefix, node.name)
            yield qualname, node
            yield from _classes(qualname, node.body)


def _members(node: ast.ClassDef) -> frozenset[str]:
    """What a class's body binds, and what its methods assign on `self`."""
    own = _scope("", "", node.body, defines=False).keys()
    assigned = {
        target.attr
        for method in _own_nodes(node.body)
        if isinstance(method, ast.FunctionDef | ast.AsyncFunctionDef)
        and (receiver := _receiver(method))
        for target in ast.walk(method)
        if isinstance(target, ast.Attribute)
        and isinstance(target.ctx, ast.Store)
        and isinstance(target.value, ast.Name)
        and target.value.id == receiver
    }
    return frozenset(own) | assigned


def _receiver(node: Function) -> str | None:
    """A method's first parameter, `self` or a class method's `cls`, whose
    attributes are its class's members; none of a static method."""
    decorators = {d.id for d in node.decorator_list if isinstance(d, ast.Name)}
    positional = (*node.args.posonlyargs, *node.args.args)
    if positional and "staticmethod" not in decorators:
        return positional[0].arg
    else:
        return None


def _type_parameters(node: Function | ast.ClassDef) -> Iterator[str]:
    for parameter in node.type_params:
        match parameter:
            case ast.TypeVar(name=name) | ast.ParamSpec(name=name):
                yield name
            case ast.TypeVarTuple(name=name):
                yield name
            case _:
                raise AssertionError(parameter)


def _parameters(args: ast.arguments) -> Iterator[str]:
    yield from (a.arg for a in (*args.posonlyargs, *args.args, *args.kwonlyargs))
    yield from (a.arg for a in (args.vararg, args.kwarg) if a)


def _defaults(args: ast.arguments) -> Iterator[ast.expr]:
    yield from args.defaults
    yield from (d for d in args.kw_defaults if d)


def _annotations(node: Function) -> Iterator[ast.expr]:
    args = node.args
    every = (*args.posonlyargs, *args.args, *args.kwonlyargs, args.vararg, args.kwarg)
    yield from (a.annotation for a in every if a and a.annotation)
    yield from [node.returns] if node.returns else []
