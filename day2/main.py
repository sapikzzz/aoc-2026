import sys

def main():
    waypoints = 'roygbv'
    curr_pos = 0
    test_travel = sys.argv[1] 
    full_dist = 0

    for next_destination in test_travel:
        dest = waypoints.find(next_destination) # index of the destination
        dist = dest - curr_pos # distance to waypoint
        if dist <= 0:   # in case our destination is behind or on the same index 
                        # we need to come back to the beginning of the waypoints array
            dist = 6 + dist

        curr_pos = dest
        full_dist += dist

    print(full_dist)



if __name__ == "__main__":
    main()
