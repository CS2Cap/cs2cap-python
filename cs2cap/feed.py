
"""Streaming client for the CS2Cap real-time feeds.

The generated ``FeedApi`` methods read the whole response body before they
return. A feed response never ends, so calling them directly blocks forever.
``FeedStream`` wraps those methods, consumes the response incrementally, and
yields decoded Server-Sent Events as they arrive.

Example:
    import os

    import cs2cap

    configuration = cs2cap.Configuration(access_token=os.environ["CS2C_API_KEY"])

    with cs2cap.ApiClient(configuration) as client:
        feed = cs2cap.FeedStream(client)

        for event in feed.stream_prices(providers=["steam"], item_ids=[17464]):
            for item in event.items:
                print(item.item_id, item.change, item.price)

This module is maintained by hand in the CS2Cap API repository and injected
into the generated SDK at build time; openapi-generator cannot emit streaming
clients.
"""

from __future__ import annotations

import codecs
import json
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

from cs2cap.api.feed_api import FeedApi
from cs2cap.exceptions import ApiException

if TYPE_CHECKING:
    from cs2cap.api_client import ApiClient

__all__ = ["FeedEvent", "FeedItemChange", "FeedStream"]

_READ_CHUNK_SIZE = 65536


@dataclass(frozen=True)
class FeedItemChange:
    """One item-level change carried by a feed event."""

    item_id: int
    """Exact catalog item ID. Unique per phase — key your local state on this."""

    market_hash_name: str | None
    """Full item name. Shared across every phase of a phased item."""

    change: str
    """One of ``added``, ``updated``, or ``removed``."""

    price: int | None
    """Price in USD minor units (``2550`` = ``$25.50``). ``None`` when removed."""

    qty: int | None
    """Listing count (prices feed) or open buy orders (bids feed). ``0`` when removed."""

    phase: str | None
    """Doppler phase, or ``None`` for non-phased items."""

    @classmethod
    def _from_payload(cls, payload: dict[str, Any]) -> FeedItemChange:
        return cls(
            item_id=payload.get("item_id"),
            market_hash_name=payload.get("market_hash_name"),
            change=payload.get("change", ""),
            price=payload.get("price"),
            qty=payload.get("qty"),
            phase=payload.get("phase"),
        )


@dataclass(frozen=True)
class FeedEvent:
    """A single decoded event from a feed connection."""

    event: str
    """Event name: ``ready``, ``prices.changed``, or ``bids.changed``."""

    data: dict[str, Any] = field(repr=False)
    """Raw decoded payload, for anything the typed accessors below do not cover."""

    @property
    def provider(self) -> str | None:
        """Provider the change came from. ``None`` on the ``ready`` event."""
        value = self.data.get("provider")
        return value if isinstance(value, str) else None

    @property
    def seen_at(self) -> str | None:
        """When the change was detected, ISO 8601. ``None`` on the ``ready`` event."""
        value = self.data.get("seen_at")
        return value if isinstance(value, str) else None

    @property
    def items(self) -> list[FeedItemChange]:
        """Item changes in this event. Empty on the ``ready`` event."""
        raw = self.data.get("items")
        if not isinstance(raw, list):
            return []
        return [FeedItemChange._from_payload(item) for item in raw if isinstance(item, dict)]


def _decode_frame(frame: str) -> FeedEvent | None:
    """Decode one SSE frame.

    Returns ``None`` for frames carrying no event, such as the ``: ping``
    heartbeat comments sent while the stream is idle.
    """
    event_name: str | None = None
    data_lines: list[str] = []

    for raw_line in frame.split("\n"):
        line = raw_line.rstrip("\r")
        if not line or line.startswith(":"):
            continue

        name, _, value = line.partition(":")
        if value.startswith(" "):
            value = value[1:]
        if name == "event":
            event_name = value
        elif name == "data":
            data_lines.append(value)

    if event_name is None or not data_lines:
        return None
    return FeedEvent(event=event_name, data=json.loads("\n".join(data_lines)))


def _decode_events(response: Any) -> Iterator[FeedEvent]:
    """Decode an SSE byte stream into events, closing the response when done.

    Reads with ``read1`` rather than iterating the response directly: urllib3's
    line iteration blocks until its 64 KiB read buffer fills, which would hold
    events back until long after they arrived — the exact opposite of a feed.
    """
    decoder = codecs.getincrementaldecoder("utf-8")()
    buffer = ""

    try:
        while True:
            chunk = response.read1(_READ_CHUNK_SIZE)
            if not chunk:
                break

            buffer = (buffer + decoder.decode(chunk)).replace("\r\n", "\n")
            while True:
                frame, separator, rest = buffer.partition("\n\n")
                if not separator:
                    break
                buffer = rest
                event = _decode_frame(frame)
                if event is not None:
                    yield event
    finally:
        response.close()
        response.release_conn()


def _raise_for_status(response: Any) -> None:
    """Raise ApiException on a failed connect.

    The generated ``*_without_preload_content`` methods skip the status check
    the buffered variants perform, so an expired key or an exhausted connection
    slot would otherwise look like an empty stream.
    """
    if 200 <= response.status <= 299:
        return
    try:
        body = response.data.decode("utf-8", errors="replace")
    except Exception:  # pragma: no cover - body is best-effort context only
        body = None
    finally:
        response.close()
        response.release_conn()
    raise ApiException.from_response(http_resp=response, body=body, data=None)


class FeedStream:
    """Client for the CS2Cap real-time price and bid feeds.

    Each stream method opens one Server-Sent Events connection and returns an
    iterator of :class:`FeedEvent`. Iteration blocks until the next event
    arrives and ends when the server closes the connection; closing the
    iterator (or leaving the ``for`` loop) releases the connection.

    The feed has no replay buffer, so a dropped connection means changes may
    have been missed. Re-fetch current state from ``/prices`` or ``/bids``
    before reconnecting rather than resuming from the last event seen.
    """

    def __init__(self, api_client: ApiClient | None = None) -> None:
        self._api = FeedApi(api_client)

    def stream_prices(
        self,
        providers: list[str] | None = None,
        item_ids: list[int] | None = None,
        market_hash_names: list[str] | None = None,
    ) -> Iterator[FeedEvent]:
        """Stream price changes.

        :param providers: Providers to stream. Omit to stream all providers.
        :param item_ids: Exact catalog item IDs to filter on. Preferred over
            ``market_hash_names`` for phased items, where one name covers every phase.
        :param market_hash_names: Item names to filter on. Combined with
            ``item_ids``, at most 100 values per connection.
        :return: Iterator of ``ready`` and ``prices.changed`` events.
        """
        response = self._api.subscribe_to_price_changes_without_preload_content(
            providers=providers,
            item_ids=item_ids,
            market_hash_names=market_hash_names,
        )
        _raise_for_status(response)
        return _decode_events(response)

    def stream_bids(
        self,
        providers: list[str] | None = None,
        item_ids: list[int] | None = None,
        market_hash_names: list[str] | None = None,
    ) -> Iterator[FeedEvent]:
        """Stream buy-order (bid) changes.

        Takes the same filters as :meth:`stream_prices`.

        :return: Iterator of ``ready`` and ``bids.changed`` events.
        """
        response = self._api.subscribe_to_bid_changes_without_preload_content(
            providers=providers,
            item_ids=item_ids,
            market_hash_names=market_hash_names,
        )
        _raise_for_status(response)
        return _decode_events(response)
