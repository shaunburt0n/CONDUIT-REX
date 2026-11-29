"""Start CONDUIT, or manage API keys in the operating system's credential store.

  python -m backend                 start the server and open the browser
  python -m backend --no-browser    start without opening the browser
  python -m backend set-key NAME    store an API key (prompted, not echoed)
  python -m backend delete-key NAME remove a stored key
"""
import argparse
import getpass
import secrets
import threading
import webbrowser

import uvicorn

HOST, PORT = "127.0.0.1", 8765


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m backend", description="CONDUIT local server")
    parser.add_argument("--no-browser", action="store_true", help="do not open the browser automatically")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("set-key", help="store an API key").add_argument("name")
    commands.add_parser("delete-key", help="remove a stored API key").add_argument("name")
    args = parser.parse_args()

    if args.command in ("set-key", "delete-key"):
        from .credentials import NAME_PATTERN, KeyringStore
        if not NAME_PATTERN.match(args.name):
            parser.error("key names use lowercase letters, digits, '-' or '_' (e.g. 'openai')")
        store = KeyringStore()
        try:
            if args.command == "set-key":
                value = getpass.getpass(f"API key for '{args.name}' (input hidden): ").strip()
                if not value:
                    parser.error("no key entered")
                store.set(args.name, value)
                print(f"Stored '{args.name}' in the operating system's credential store.")
            else:
                store.delete(args.name)
                print(f"Removed '{args.name}'.")
        except Exception as exc:  # keyring errors, e.g. deleting a key that does not exist
            parser.error(f"credential store: {type(exc).__name__}")
        return

    from .app import create_app
    token = secrets.token_urlsafe(32)
    # The token travels in the URL fragment (#...), which browsers never send to the server,
    # so it does not appear in access logs. The page moves it into sessionStorage.
    url = f"http://{HOST}:{PORT}/#launch={token}"
    if not args.no_browser:
        threading.Timer(1.0, webbrowser.open, args=(url,)).start()
    print(f"CONDUIT is starting. If the browser does not open, visit:\n  {url}\n"
          "Keep this link private; it is valid until the server stops.")
    uvicorn.run(create_app(session_token=token), host=HOST, port=PORT)


if __name__ == "__main__":
    main()
