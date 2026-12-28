import heapq
class Twitter:

    def __init__(self):
        self.counter = 0
        self.user = defaultdict(list)
        self.following = defaultdict(set)
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user[userId].append((self.counter, tweetId))
        self.counter += 1
    def getNewsFeed(self, userId: int) -> List[int]:
        news = list(self.user[userId])
        for follow in self.following[userId]:
            userList = self.user[follow]
            news.extend(userList)
        answer = []
        for time, tweetId in news:
            answer.append((-time, tweetId))
        heapq.heapify(answer)
        count = 0
        output = []
        while answer and count < 10:
            time, tweetId = heapq.heappop(answer)
            output.append(tweetId)
            count += 1
        return output
    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
