class Twitter:

    def __init__(self):
        self.count = 0
        self.feedMap = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.feedMap[userId].append([self.count, tweetId])
        if len(self.feedMap[userId]) > 10:
            self.feedMap[userId].pop(0)
        self.count-=1
            

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.followMap[userId].add(userId)
        for f in self.followMap[userId]:
            if f in self.feedMap:
                index = len(self.feedMap[f]) - 1
                count, tweetId = self.feedMap[f][index]
                heapq.heappush(minHeap, [count, tweetId, f, index-1])
        while minHeap and len(res) < 10:
            count, tweetId, f, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.feedMap[f][index]
                heapq.heappush(minHeap, [count, tweetId, f, index-1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
        
