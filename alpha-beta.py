
values = [3, 5, 6, 9, 1, 2, 0, -1]

def minimax(depth, index, is_max, alpha, beta):

    # If leaf node is reached
    if depth == 3:
        return values[index]

    if is_max:
        best = float("-inf")

        for i in range(2):
            score = minimax(depth + 1, index * 2 + i,
                            False, alpha, beta)

            best = max(best, score)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Branch pruned")
                break

        return best

    else:
        best = float("inf")

        for i in range(2):
            score = minimax(depth + 1, index * 2 + i,
                            True, alpha, beta)

            best = min(best, score)
            beta = min(beta, best)

            if beta <= alpha:
                print("Branch pruned")
                break

        return best


result = minimax(0, 0, True,
                 float("-inf"), float("inf"))

print("Optimal value:", result)
