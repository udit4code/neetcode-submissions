import heapq as hq
class Solution:
    def isNStraightHand(self, hands: List[int], groupSize: int) -> bool:
        if groupSize == 1:
            return True # Where each group consists of only 1 hand -> Special Case
        priority_queue = [ ]
        for hand in hands:
            priority_queue.append(hand)
        hq.heapify(priority_queue)
        groups_formed = 0
        while priority_queue and len(priority_queue) % groupSize == 0:
            group_so_far = [ ]
            deferred = [ ]
            while priority_queue:
                hand = hq.heappop(priority_queue)
                if not group_so_far:
                    group_so_far.append(hand)
                else:
                    if group_so_far[-1] + 1 == hand:
                        group_so_far.append(hand)
                        if len(group_so_far) == groupSize:
                            groups_formed += 1
                            print(f"group_so_far : {group_so_far}")
                            break
                    else:
                        deferred.append(hand)
            if deferred:
                for hand in deferred:
                    hq.heappush(priority_queue, hand)
        return groups_formed * groupSize == len(hands)