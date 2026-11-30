"""Choose a channel workflow from an interpreted request and observed state."""
import argparse
from typing import Literal

Intent = Literal["new-channel", "grow", "resume", "stalled", "ideas"]
ChannelState = Literal["unknown", "unpublished", "published"]


def route_channel(intent: Intent, state: ChannelState, *, has_project: bool) -> str:
    if intent == "ideas":
        return "ideas-only"
    if intent == "new-channel":
        return "new-channel"
    if intent == "stalled" and (state == "published" or has_project and state == "unknown"):
        return "stalled-growth"
    if has_project:
        return "ongoing-growth"
    if state == "unpublished":
        return "new-channel"
    if state == "published":
        return "existing-channel"
    return "inspect-channel"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--intent", required=True,
                        choices=("new-channel", "grow", "resume", "stalled", "ideas"))
    parser.add_argument("--channel-state", default="unknown",
                        choices=("unknown", "unpublished", "published"))
    parser.add_argument("--has-project", action="store_true")
    args = parser.parse_args(argv)
    print(route_channel(args.intent, args.channel_state, has_project=args.has_project))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
