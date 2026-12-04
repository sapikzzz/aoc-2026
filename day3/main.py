import sys
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def create_kernel(max_size: int) -> []:
    row_edge = [1] + [0] * (max_size - 2) + [1]
    row_mid  = [0] * max_size
    return np.array([row_edge] + [row_mid] * (max_size - 2) + [row_edge])


def main():
    x = sys.argv[1].split('\n')
    grid = np.array([list(line) for line in x])
    binary = grid == '#'
    result = 0
    for size in range(2, len(grid[0])):
        kernel = create_kernel(size)
        windows = sliding_window_view(binary, window_shape=kernel.shape)
        matches = windows[:, :, kernel == 1].all(axis=-1)

        result += matches.sum()

    print(result)

if __name__ == "__main__":
    main()
