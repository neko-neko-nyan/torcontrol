import asyncio

from torcontrol.async_connection import connect


async def main():
    with await connect('127.0.0.1', 9995) as cs:
        await cs.auth()

        await cs.set_events('CIRC')

        version = await cs.get_info('version')
        print(version)


if __name__ == '__main__':
    asyncio.run(main())
