"""What a subscription names: a source of messages. Each arena's host offers its
own (`browser.py`); the one every host has is here.
"""

from dataclasses import dataclass

from ..wire import Kind


class Subscription[Message]:
    """A source of messages a machine wants kept running. Each arena's host
    defines the kinds it offers (`browser.py`), as frozen dataclasses: the loop
    only compares them, and the wire names each by its class. A source that sends
    messages names the kind they arrive as.
    """


@dataclass(frozen=True)
class Inbox[Message](Subscription[Message]):
    """Messages of the kind `message`, from whatever outside source the host
    wires to it.
    """

    message: Kind[Message]
