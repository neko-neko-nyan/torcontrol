import asyncio

from torcontrol.async_connection import connect
from torcontrol.events import EventDispatcher, BandwidthEvent, LogEvent

d = EventDispatcher()


@d.handler('LOG')
def on_log(event: LogEvent):
    print(f"[{event.severity}] {event.text}")


@d.handler(BandwidthEvent)
def on_bandwidth(event: BandwidthEvent):
    print(f'[BW] IN={event.bytes_read} OUT={event.bytes_written}')


async def main():
    with await connect('127.0.0.1', 9995, dispatcher=d) as cs:
        await cs.auth()

        await cs.set_events('INFO', 'WARN', BandwidthEvent)

        while True:
            await asyncio.sleep(60)


if __name__ == '__main__':
    asyncio.run(main())
