import sys
from collections import Counter

def find_distance(travel: str) -> int: 
    waypoints = 'roygbv'
    curr_pos = 0
    full_dist = 0
    
    for dest in travel:
        dest_id = waypoints.find(dest) # index of the destination
        dist = dest_id - curr_pos # distance to waypointk
        if dist <= 0:   # in case our destination is behind or on the same index 
                        # we need to come back to the beginning of the waypoints array
            dist = 6 + dist

        curr_pos = dest_id
        full_dist += dist
    return full_dist

def find_furthest(travel: str) -> str:
    waypoints = 'roygbv'
    new_route = ''
    c = Counter(travel)

    for wp_id in [0, -1, -2, -3, -4, -5]:
        for _ in range(0, c[waypoints[wp_id]]):
            new_route += waypoints[wp_id]
    return new_route

def main():    
    print(find_distance(sys.argv[1]))
    xdd = find_furthest(sys.argv[1])
    print(xdd)
    print(find_distance(xdd))

if __name__ == "__main__":
    main()
