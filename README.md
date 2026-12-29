# Hello World

A very small app for trying out how [Open Layer Interop](#what-is-open-layer-interop) installs apps from GitHub. Its page says hello, and counts how often it did.

**It is only a test.** Its packages are signed with a key made for trying things out, so the signature doesn't tell you who made them. Don't trust that key for anything else.

| File | What it is |
|---|---|
| `hello.py` | The app. It needs nothing but Python |
| `Containerfile` | How its container is made |
| `app.json` | What the app is and what it asks for, as an owner reads it before installing it |

Each [release](https://github.com/mhollar/oli-hello-world/releases) has one package, whose name ends in `.oli`, for computers with an Intel or AMD processor. The fingerprint of the key is:

```
7dee 0d02 e641 d611 e2a7 e127 2f1c 66b3 8150 50f3 73f1 7efd 853f da50 a904 38fe
```

The app asks for nothing about a building, so its page doesn't ask anyone to sign in. An app that shows something about a building has to.

## Trying it without Open Layer Interop

```bash
podman build --tag hello-world .
podman run --rm --publish 127.0.0.1:8000:8000 --tmpfs /data:mode=777 hello-world
```

Then open http://localhost:8000.

## What is Open Layer Interop?

A layer between a building's systems and the apps that use their data. It is still being developed, and isn't public yet.

## License

[Apache 2.0](LICENSE)
