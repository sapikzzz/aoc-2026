import sys
from collections import Counter

WAYPOINTS = 'roygbv'

def find_distance(travel: str) -> int: 
    curr_pos = 0
    full_dist = 0
    
    for dest in travel:
        dest_id = WAYPOINTS.find(dest)
        dist = dest_id - curr_pos
        dist = (dist - 1) % len(WAYPOINTS) + 1

        curr_pos = dest_id
        full_dist += dist
    return full_dist

def find_longest_travel(travel: str) -> str:
    c = Counter(travel)
    
    # We always start from 'r', it means that the longest distance is 6 with the same waypoint 'r',
    # Then we go backwards, as the next longest distance is behind the current longest
    # In simple words, we go through the waypoint backwards
    backwards_order = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    result = ''.join(letter * c[letter] for letter in backwards_order)
    return result

def main():    
    input_travel = sys.argv[1]
    print(find_distance(input_travel))
    longest_travel = find_longest_travel(input_travel)
    print(longest_travel)
    print(find_distance(longest_travel))

if __name__ == "__main__":
    main()
