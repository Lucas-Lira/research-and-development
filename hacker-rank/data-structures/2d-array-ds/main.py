#!/bin/python3


#
# Complete the 'hourglassSum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#


# def hourglassSum(arr):
#     max_sum = -10000
#     for i in range(6):
#         for j in range(6):
#             if (i + 1) < 6 and (i - 1) > 0 and (j + 1) < 6 and (j - 1 > 0):
#                 sum = arr[i][j] + arr[i - 1][j] + arr[i - 1][j - 1] + arr[i - 1][j + 1]
#                 sum += arr[i + 1][j] + arr[i + 1][j - 1] + arr[i + 1][j + 1]
#                 max_sum = max(max_sum, sum)
#     return max_sum


# Alternative: 16 hourglasses on a 6x6 grid. Iterate top-left of each pattern
# (i, j in 0..3) instead of scanning all 36 cells and filtering with ifs.
# That drops wasted iterations, avoids a magic sentinel, and indexes the
# standard a b c / d / e f g shape from the top row (not the waist).
#
def hourglassSum(arr):
    return max(
        arr[i][j]
        + arr[i][j + 1]
        + arr[i][j + 2]
        + arr[i + 1][j + 1]
        + arr[i + 2][j]
        + arr[i + 2][j + 1]
        + arr[i + 2][j + 2]
        for i in range(4)
        for j in range(4)
    )


if __name__ == "__main__":
    # fptr = open(os.environ["OUTPUT_PATH"], "w")

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))

    result = hourglassSum(arr)

    print(result)

    # fptr.write(str(result) + "\n")

    # fptr.close()
