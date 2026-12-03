"""Build a week-by-week study plan from Microsoft Learn search results."""

import argparse
import asyncio

from docs_client import DocsSearch, add_connection_arguments, connect_docs


def study_weeks(value: str) -> int:
    """Bound the plan duration and therefore the number of remote calls."""
    try:
        weeks = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Weeks must be an integer from 1 to 12.") from exc
    if not 1 <= weeks <= 12:
        raise argparse.ArgumentTypeError("Weeks must be an integer from 1 to 12.")
    return weeks


async def build_plan(search: DocsSearch, topic: str, weeks: int) -> str:
    """Retrieve material for each week without inventing documentation links."""
    topic = topic.strip()
    if not topic:
        raise ValueError("Topic cannot be empty.")
    if not 1 <= weeks <= 12:
        raise ValueError("Weeks must be from 1 to 12.")
    sections = [f"# Study plan: {topic}", "", "Search-based suggestions, not a certification syllabus."]
    for week in range(1, weeks + 1):
        if week == 1:
            focus = "fundamentals and prerequisites"
        elif week == weeks:
            focus = "review and hands-on project"
        else:
            focus = f"hands-on tutorial part {week - 1}"
        material = await search.search(f"{topic} {focus}")
        sections.extend([
            "",
            f"## Week {week}: {focus}",
            "",
            material,
            "",
            "Read the linked material, complete an exercise, and record what you learned.",
        ])
    return "\n".join(sections)


async def main() -> None:
    """Accept a topic and duration, retrieve sources, and print a Markdown plan."""
    parser = argparse.ArgumentParser(description=__doc__)
    add_connection_arguments(parser)
    parser.add_argument("--topic", help="Study topic; prompted for if omitted.")
    parser.add_argument("--weeks", type=study_weeks, help="Duration from 1 to 12 weeks.")
    args = parser.parse_args()
    topic = args.topic if args.topic is not None else input("Study topic: ")
    if not topic.strip():
        parser.error("Topic cannot be empty.")
    weeks = args.weeks if args.weeks is not None else study_weeks(input("Weeks (1-12): "))
    async with connect_docs(args.server, legacy_server=args.legacy_server) as search:
        print(await build_plan(search, topic, weeks))


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
