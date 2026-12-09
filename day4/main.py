def check_barcode(code: str) -> int:
    if not any(c != '?' for c in code):
        return 1

    # No '?'
    if '?' not in code:
        for window_size in range(1, len(code)):
            test_code = code[0:window_size]
            x = test_code * (len(code) // window_size)
            x += test_code[0:len(code)-len(x)]
            if x == code:
                return window_size

    # Mix
    truth_array = [x == '?' for x in code]
    for window_size in range(1, len(code)):
        valid = True
        pattern = ['?'] * window_size
        test_code = code[0:window_size]
        for i, c in enumerate(code):
            if truth_array[i]:
                continue
            # Complete the pattern for every letter in code
            j = i % window_size
            if pattern[j] == '?':
                pattern[j] = c
            elif pattern[j] != c:
                valid = False
                break
        if valid:
            return len(pattern)
    
    return len(code)

def main():
    with open('puzzle_input.txt') as f: 
        input = f.read().split('\n') 
        input_merged = ''.join(input)
        result = 0
        input.pop()
        for code in input:
            result += check_barcode(code)
            # print(check_barcode(code))
        # print(check_barcode('?rv'))
        print(result)
        print(check_barcode(input_merged))

if __name__ == "__main__":
    main()
