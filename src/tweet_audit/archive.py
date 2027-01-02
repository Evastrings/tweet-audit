# parse the archive

import html
import json
from collections.abc import Iterator
from pathlib import Path
from datetime import datetime

from models import Tweet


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

    account_data = load_js_array(account_path)
    username = account_data[0]["account"]["username"]

    return username



def parse_tweet(raw: dict, username: str, *, skip_retweets: bool = True) -> Tweet | None:
    """Convert one raw entry into a Tweet, or None if it should be skipped."""
    # TODO:
    #   - get the inner dict (raw["tweet"]); return None if missing
    tweet_data = raw.get("tweet")

    if tweet_data is None:
        return None
    
    #   - need id_str, full_text, created_at; return None if any is missing/empty
    tweet_id = tweet_data.get("id_str")
    tweet_text = tweet_data.get("full_text")
    tweet_date = tweet_data.get("created_at")

    if not tweet_id or not tweet_text or not tweet_date:
        return None

    #   - skip if skip_retweets and the text starts with "RT @"
    if skip_retweets and tweet_text.startswith("RT @"):
        return None
    
    #   - html.unescape the text
    tweet_text = html.unescape(tweet_text)

    #   - parse created_at into a datetime
    tweet_date = datetime.strptime(tweet_date, "%a %b %d %H:%M:%S %z %Y")

    #   - build the url
    tweet_url = f"https://x.com/{username}/status/{tweet_id}"

    parsed = Tweet(
        id = tweet_id,
        text = tweet_text,
        created_at = tweet_date,
        url = tweet_url
    )

    return parsed


def iter_tweets(archive_dir: Path, *, skip_retweets: bool = True) -> Iterator[Tweet]:
    """Yield every valid, de-duplicated Tweet from the archive's data folder."""
    # TODO: username from account.js, then loop over tweets*.js files (sorted),
    account_filepath = archive_dir / "account.js"
    username = load_username(account_filepath)

    all_tweetjs = sorted(archive_dir.glob("tweets*.js"))

    #       parse each entry, skip duplicates by id
    seen_ids = set()
    for file in all_tweetjs:
        data = load_js_array(file)

        for datum in data:
            parsed_datum = parse_tweet(datum, username, skip_retweets=skip_retweets)
            if parsed_datum is None:
                continue
            if parsed_datum.id not in seen_ids:
                seen_ids.add(parsed_datum.id)
                yield parsed_datum



p = Path('archive/data/tweets.js')

# print(load_js_array(p)[:1])

pp = Path('archive/data/account.js')

print(load_username(pp))

archive_dr = Path("archive/data")
tweets = iter_tweets(archive_dr)

print(type(tweets))
print(next(tweets))

print(2)
print(next(tweets))

print(3)
print(next(tweets))