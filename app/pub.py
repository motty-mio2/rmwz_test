from argparse import ArgumentParser
from pathlib import Path
import time
import zenoh


def main():
    config = zenoh.Config().from_file(Path(__file__).parent / "config.json")
    session = zenoh.open(config)
    pub = session.declare_publisher(
        "hello",
    )

    now = time.time()
    print("Subscriber started")

    while True:
        if time.time() - now > 10:
            break
        pub.put("world")
        time.sleep(1)

    print("Shutting down subscriber")
    session.close()


if __name__ == "__main__":
    ArgumentParser().parse_args()
    main()
