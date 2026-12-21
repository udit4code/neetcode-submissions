from collections import deque
import heapq
from typing import List

class User:
    def __init__(self, user_id):
        self.id = user_id
        # Why deque ? Because for a given user, we want to keep the 10 Most Recent Tweets only.
        # Why ? This aligns well with real-world scalable feed systems: We don’t keep unlimited tweet history in-memory for feed queries.
        # We limit recent N per person, and older data gets handled by archive systems or deep queries.
        self.tweet_ids = deque([])  # Monotonic in terms of increasing order of timestamp
        self.follows_ids = {self.id}
        # By default, a user follows itself -> This assumption helps in compiling its feed


class Tweet:
    def __init__(self, tweet_id, timestamp):
        self.id = tweet_id
        self.timestamp = timestamp


class Twitter:
    __global_clock = 0

    def __init__(self):
        self.user_id_to_user_map = {}
        self.tweet_id_to_tweet_map = {}
        self.max_tweets_count_per_user = 10

    def get_timestamp(self):
        timestamp = self.__global_clock
        self.__global_clock += 1
        return timestamp

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Time Complexity : O(1)
        if userId not in self.user_id_to_user_map:
            self.user_id_to_user_map[userId] = User(userId)
        self.tweet_id_to_tweet_map[tweetId] = Tweet(tweetId, self.get_timestamp())
        self.user_id_to_user_map[userId].tweet_ids.append(tweetId)
        if len(self.user_id_to_user_map[userId].tweet_ids) > self.max_tweets_count_per_user:
            self.user_id_to_user_map[userId].tweet_ids.popleft()

    def getNewsFeed(self, userId: int) -> List[int]:
        # Time Complexity : O(F × 10 × log 10) , where F is the number of users followed by userId
        if userId in self.user_id_to_user_map:
            min_heap = []
            user = self.user_id_to_user_map[userId]

            for followee_id in user.follows_ids:
                followee = self.user_id_to_user_map[followee_id]
                # If we keep the 10 most recent tweets for a user, then, we can speed up by ignoring very old tweets.
                for tweet_id in followee.tweet_ids:
                    tweet = self.tweet_id_to_tweet_map[tweet_id]
                    heapq.heappush(min_heap, (tweet.timestamp, tweet.id))
                    # Keep heap size at most 10
                    if len(min_heap) > 10:
                        heapq.heappop(min_heap)

            # Now the heap has up to 10 most recent tweets (min-heap)
            # Extract in reverse order (most recent first)
            result = []
            while min_heap:
                result.append(heapq.heappop(min_heap)[1])
            return result[::-1]
        return []

    def follow(self, followerId: int, followeeId: int) -> None:
        # Time Complexity : O(1)
        if followerId not in self.user_id_to_user_map:
            self.user_id_to_user_map[followerId] = User(followerId)
        if followeeId not in self.user_id_to_user_map:
            self.user_id_to_user_map[followeeId] = User(followeeId)
        self.user_id_to_user_map[followerId].follows_ids.add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Time Complexity : O(1)
        assert followerId in self.user_id_to_user_map, f"followerId {followerId} not present in user_id_to_user_map"
        assert followeeId in self.user_id_to_user_map, f"followeeId {followeeId} not present in user_id_to_user_map"
        if followerId != followeeId:
            # We want to prevent self unfollow 
            self.user_id_to_user_map[followerId].follows_ids.discard(followeeId)
        
