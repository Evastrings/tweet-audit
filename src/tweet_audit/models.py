# dataclasses: Tweet, Verdict

from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Tweet:
    id: str
    text: str
    created_at: datetime # parsed so I can sort and filter by date
    url: str


@dataclass(frozen=True)
class Verdict:
    tweet_id: str
    flagged: bool
    reasons: tuple[str, ...] = ()


my_twt = Tweet('0234', 'hxdlab', 22-12-1026, 'https://x.com/hxdlab/status')

maki_tweet = Tweet(
    id="12345",
    text="I love watching anime!",
    created_at="2026-12-20",
    url="https://x.com/maki/status/12345"
)

print(my_twt)
print(maki_tweet)

text = open("archive/data/tweets.js", encoding="utf-8").read()
print(text[:60])
start = text.index("[")
data = json.loads(text[start:])
print(len(data), data[0].keys())

# ====================================================================================

# exercise 1
from dataclasses import dataclass

@dataclass(frozen=True)
class Tweet():
    id: str
    text: str
    created_at: str
    url: str

twt1 = Tweet(
    '13204',
    'It\'s the choice of Stein\'s Gate',
    '02-23-1998',
    'https://x.com/rintarou/status/975432'
)

twt2 = Tweet(
    '21748',
    'Just watched a movie where a CGI shark jumped into an helicopter',
    '10-15-2024',
    'https://x.com/asanagi/status/73209'
)

print(twt1)
print(twt2)

# twt1.text = 'El Psy Congroo'
# twt2.text = 'I love Maki Maehara'

# print("AFTER MODIFICATION")
# print(twt1)
# print(twt2)

# exercise 2
import json

print("\nEXERCISE 2 BEGINS")

# t = "I love anime"
# print(t.index('a'))
text = open('archive/data/tweets.js', encoding="utf-8").read()
start = text.index("[")

data = json.loads(text[start:])

# print(data[0])
print(data[0]["tweet"].keys())
print(data[0]["tweet"]["full_text"])
# print(data[0]["tweet"]["entities"])
# print(data[0]["tweet"]["entities"]["media"])
print(data[0]["tweet"]["id"])
print(data[0]["tweet"]["created_at"])
# print()
# print(data[0]["tweet"]["entities"]["media"][0]["id"])
# ll = data[0]["tweet"]["entities"]["media"]

# print('\nPRINITNG OUT LIST MEDIA\n')
# for i, lt in enumerate(ll):
#     print(f"{i} -> {lt}")

# print(ll[0].keys())


# ID, TEXT, CREATED AT, URL 
test_tweets = []
for test in data:
    test_tweet = Tweet(
        test["tweet"]["id"],
        test["tweet"]["full_text"],
        test["tweet"]["created_at"],
        f"http://x.com/hxdlab/status/{test["tweet"]["id"]}"
    )

    test_tweets.append(test_tweet)



print("\nAFTER STORING IN TWEETS()\n")

# print(test_tweets[:10])
for i in range(10):
    print(test_tweets[i])
    print('\n')