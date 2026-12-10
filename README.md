# TNY Robotics Python SDK

Asynchronous, typed Python client for the TNY-360 WebSocket API.

[Website](https://tny-robotics.com/) | [PyPI](https://pypi.org/project/tny-robotics-sdk/) | [Discord](https://discord.gg/XGABkx5A4y)

## Install

```bash
pip install tny-robotics-sdk
```

## Quick start

```python
import asyncio
from tny_robotics import TNY360, Vec3f


async def main():
    robot = TNY360("192.168.4.1")
    await robot.connect()
    try:
        versions = await robot.system.ping()
        print(versions.protocol_version)

        stats = await robot.system.get_statistics()
        print(stats.temp_c, stats.cpu_usage.core0)

        await robot.body.set_target_velocity(Vec3f(x=0.1, y=0.0, z=0.0))
    finally:
        await robot.disconnect()


asyncio.run(main())
```
## Regenerate from firmware documentation

This SDK is automatically generated from the TNY-360 firmware's API reference.

The generator reads the firmware's `api_ref.json` and writes the generated
types, error catalog, modules / actions, and TNY-360 facade into
`src/tny_robotics`:

```bash
python extras/sdk_gen.py path/to/api_ref.json
```

An alternate destination can be passed as a second argument:

```bash
python extras/sdk_gen.py path/to/api_ref.json path/to/sdk
```

`extras/api_ref.py` defines and validates the Python representation of the
firmware API reference. Generated source files are marked; edit the reference
or generator rather than editing those files directly.

## Development

Run the SDK tests with:

```bash
python -m unittest discover -s tests
```

## Contributing

Found a bug or want to add a feature? [Open an issue](https://github.com/TNY-Robotics/SDK-Python/issues) or submit a pull request.

## License

This project is distributed under the MIT License.
