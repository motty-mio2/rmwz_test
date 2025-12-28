from pathlib import Path
import time
import zenoh


def callback(sample: zenoh.Sample):
    print(f"Received: {sample.key_expr} {sample.payload}")


def main():
    config = zenoh.Config().from_file(Path(__file__).parent / "config.json")
    session = zenoh.open(config)
    session.declare_subscriber("*", callback)

    now = time.time()
    print("Subscriber started")

    while True:
        if time.time() - now > 10:
            break
        time.sleep(0.1)

    print("Shutting down subscriber")
    session.close()


if __name__ == "__main__":
    main()
