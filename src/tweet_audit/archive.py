# parse the archive

import html
import json
from collections.abc import Iterator
from pathlib import Path

# from .models import Tweet


def load_js_array(path: Path) -> list[dict]:
    """Read a 'window.YTD.x.part0 = [...]' file and return the parsed list."""
    # TODO: read with encoding="utf-8", drop everything before the first "[", json.loads
    text = path.read_text(encoding="utf-8")
    start = text.find("[")

    if start == -1:
        raise ValueError(f"No JSON array found in {path}")
    
    data = json.loads(text[start:])
    return data



def load_username(account_path: Path) -> str:
    """Return the username from account.js."""
    # TODO: use load_js_array, then dig into [0]["account"]["username"]
    # text = account_path.read_text(encoding="utf-8")
    # start = text.find("[")

    # if start == -1:
    #     raise ValueError(f"No JSON array found in {account_path}")

    account_data = load_js_array(account_path)
    username = account_data[0]["account"]["username"]

    return username



# def parse_tweet(raw: dict, username: str, *, skip_retweets: bool = True) -> Tweet | None:
#     """Convert one raw entry into a Tweet, or None if it should be skipped."""
#     # TODO:
#     #   - get the inner dict (raw["tweet"]); return None if missing
#     #   - need id_str, full_text, created_at; return None if any is missing/empty
#     #   - skip if skip_retweets and the text starts with "RT @"
#     #   - html.unescape the text
#     #   - parse created_at into a datetime
#     #   - build the url


# def iter_tweets(archive_dir: Path, *, skip_retweets: bool = True) -> Iterator[Tweet]:
#     """Yield every valid, de-duplicated Tweet from the archive's data folder."""
#     # TODO: username from account.js, then loop over tweets*.js files (sorted),
#     #       parse each entry, skip duplicates by id


p = Path('archive/data/tweets.js')

# print(load_js_array(p)[:1])

pp = Path('archive/data/account.js')

print(load_username(pp))
