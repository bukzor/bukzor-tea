from .model import Car, Engine, Settings, Startable


def typed_parameter(engine: Engine) -> None:
    engine.start()


def typed_self_attribute(car: Car) -> None:
    car.engine.start()


def inferred_local() -> bool:
    engine = Engine()
    return engine.running


def by_isinstance(x: object) -> None:
    if isinstance(x, Engine):
        x.start()


def by_match(x: object) -> int:
    match x:
        case Settings(speed=speed):
            return speed
        case Settings():
            return x.speed
        case _:
            return 0


def by_protocol(thing: Startable) -> None:
    thing.start()


def by_bound[T: Engine](thing: T) -> T:
    thing.start()
    return thing


def dataclass_keyword() -> Settings:
    return Settings(speed=1)
