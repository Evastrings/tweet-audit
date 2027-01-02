# # dataclasses: Tweet, Verdict

# from dataclasses import dataclass
# from datetime import datetime

# @dataclass(frozen=True)
# class Tweet:
#     id: str
#     text: str
#     created_at: datetime # parsed so I can sort and filter by date
#     url: str


# @dataclass(frozen=True)
# class Verdict:
#     tweet_id: str
#     flagged: bool
#     reasons: tuple[str, ...] = ()


# my_twt = Tweet('0234', 'hxdlab', 22-12-1026, 'https://x.com/hxdlab/status')

# maki_tweet = Tweet(
#     id="12345",
#     text="I love watching anime!",
#     created_at="2026-12-20",
#     url="https://x.com/maki/status/12345"
# )

# print(my_twt)
# print(maki_tweet)

# text = open("archive/data/tweets.js", encoding="utf-8").read()
# print(text[:60])
# start = text.index("[")
# data = json.loads(text[start:])
# print(len(data), data[0].keys())

# ====================================================================================

# exercise 1
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Tweet:
    id: str
    text: str
    created_at: datetime
    url: str



if __name__ == '__main__':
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

    print(data[0]["tweet"]["id"])
    print(data[0]["tweet"]["created_at"])



    # ID, TEXT, CREATED AT, URL 
    test_tweets = []
    for test in data:
        test_tweet = Tweet(
            test["tweet"]["id_str"],
            test["tweet"]["full_text"],
            test["tweet"]["created_at"],
            f"https://x.com/hxdlab/status/{test["tweet"]["id"]}"
        )

        test_tweets.append(test_tweet)



    print("\nAFTER STORING IN TWEETS()\n")

    print(len(test_tweets))
    for tweet in test_tweets[:10]:
        print(tweet)

    # =================================================================================================

    # M2 PARSING
    def parse_tweet(raw_tweet, username):

        tweet_data = raw_tweet["tweet"]
        tweet_id = tweet_data['id_str']
        text = tweet_data['full_text']
        created_at = datetime.strptime(
                tweet_data['created_at'],
                "%a %b %d %H:%M:%S %z %Y"
            )
        url = f"https://x.com/{username}/status/{tweet_id}"

        parsed = Tweet(
            id = tweet_id,
            text = text,
            created_at = created_at,
            url = url
        )

        return parsed


    print("TEST PARSE TWEET FUNC")

    tweet = parse_tweet(data[0], "hxdlab")

    print(tweet)
    print(type(tweet))
    # for tv2 in data[:10]:
    #     print(parse_tweet(tv2, 'hxdlab'))

    # date time implemtentation

    print("\nDATE TIME TESTING\n")
    date_string = "Mon Nov 30 20:23:19 +0000 2026"

    date_object = datetime.strptime(
        date_string,
        "%a %b %d %H:%M:%S %z %Y"
    )

    print(date_object)
    print(type(date_object))

    # "Fri Nov 27 21:05:43 +0000 2026"

    dstring = "Fri Nov 27 21:05:43 +0000 2026"

    dobject = datetime.strptime(
        dstring,
        "%a %b %d %H:%M:%S %z %Y"
    )

    print(dobject)


    # =====================================================================================
    # ARCHIVE PROCESSOR 


    def parse_archive(data, username):
        tweets = []
        skipped = 0

        for raw_tweet in data:
            try:
                tweet = parse_tweet(raw_tweet, username)
                tweets.append(tweet)

            except (KeyError, ValueError) as e:
                skipped += 1
                print(f"Skipped malformed tweet: {e}")

        print(f"Successfully parsed: {len(tweets)}")
        print(f"Skipped: {skipped}")

        return tweets

    # TEST PARSE ARCHIVE 
    tweets = parse_archive(data, "hxdlab")

    print(f"\nSuccessfully parsed: {len(tweets)}\n")

    for tweet in tweets[:5]:
        print(tweet)


    # ==================================================================================
    # duplicate detection
    def remove_duplicates(tweets):
        # Your implementation

        seen_ids = set()
        unique_tweets = []

        skipped = 0
        for twt in tweets:
            if twt.id not in seen_ids:
                seen_ids.add(twt.id)
                unique_tweets.append(twt)
            else:
                skipped += 1
                print(f"Duplicate found -> ({twt.id}: {twt.text})")
            
        print(f"Amounts of duplicates found: {skipped}")
        return unique_tweets

    tweats = [
        Tweet("101", "I love anime", datetime.now(), "url1"),
        Tweet("102", "Python is interesting", datetime.now(), "url2"),
        Tweet("101", "I love anime", datetime.now(), "url1"),
        Tweet("103", "I love backend development", datetime.now(), "url3")
    ]


    s_twt = remove_duplicates(tweats)

    print('\n')
    print('\n')
    print('\n')
    print(s_twt)