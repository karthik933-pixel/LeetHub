from collections import defaultdict

class Solution(object):
    def kClosest(self, points, k):
        dis = defaultdict(list)
        for pt in points:
            d = pt[0]**2 + pt[1]**2
            dis[d].append(pt)
        vals = sorted(dis.keys())
        r = []
        for d in vals:
            for pt in dis[d]:
                r.append(pt)
                if len(r) == k:
                    return r
        return r