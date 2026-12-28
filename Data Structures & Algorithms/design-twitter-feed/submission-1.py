class Twitter:

    def __init__(self):
        self.counter = 0
        self.user = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user[userId].append((self.counter, tweetId))
        self.counter += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        news = []
        for follow in [userId] + list(self.following[userId]):
            userList = self.user[follow]
            index = len(userList)-1
            if userList:
                time, tweetId = userList[index]
                news.append((-time, tweetId, follow, index))
        heapq.heapify(news)
        count = 0
        output = []
        while news and count < 10:
            time, tweetId, follow, index = heapq.heappop(news)
            output.append(tweetId)
            count += 1
            index -= 1
            if index >= 0:
                time, tweetId = self.user[follow][index]
                heapq.heappush(news, (-time, tweetId, follow, index))
        return output

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

