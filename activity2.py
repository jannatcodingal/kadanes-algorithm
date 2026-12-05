def max_front(n):
    arr = [1]*n + [-1]
    current=best=arr[0]
    for x in arr[1:]:
        if current < 0: current = x
        else: current = current + x
        if current > best: best = current
    return best
input("max_front(n) finds the max subarray sum in [1, 1, ..., 1, -1]. Press Enter: ")
print("max_front(3) =", max_front(3))
print("max_front(4) =", max_front(4))
n=int(input("Enter n (try 5 or 6): "))
guess=input("what is max_front(" + str(n) + ")? ")
input("negative at sart resets - best locks in the peak value n. Press Enter: ")
print("max_front(" + str(n) + ") =", max_front(n), " (your guess was " + guess + ")")