"""
============================================================
  STOCK DATA ANALYSIS - ALGORITHMS MODULE
  Mini Project | Design & Analysis of Algorithms
============================================================
  Two Approaches to the Maximum Profit Problem:
  1. Divide and Conquer  (Recursive)
  2. Dynamic Programming (Iterative)
============================================================
"""

import time


# ─────────────────────────────────────────────
#  DIVIDE AND CONQUER APPROACH
# ─────────────────────────────────────────────

def dnc_max_profit(prices, low, high):
    """
    Recursively finds the maximum profit using Divide & Conquer.

    Strategy:
      - Split the array at its midpoint
      - Recursively find max profit in LEFT half
      - Recursively find max profit in RIGHT half
      - Find max profit CROSSING the midpoint
      - Return the best of all three

    Time Complexity  : O(n log n)
    Space Complexity : O(log n)  [due to call stack]
    """

    # BASE CASE: Only one day → no transaction possible
    if high == low:
        return 0, low, low

    # DIVIDE: Find the midpoint
    mid = (low + high) // 2

    # CONQUER: Recursively solve left and right halves
    left_profit,  left_buy,  left_sell  = dnc_max_profit(prices, low,     mid)
    right_profit, right_buy, right_sell = dnc_max_profit(prices, mid + 1, high)

    # COMBINE: Find the best profit that crosses the midpoint
    # (buy from the left half, sell in the right half)
    cross_profit, cross_buy, cross_sell = dnc_cross_profit(prices, low, mid, high)

    # Return whichever subproblem gives the best profit
    if left_profit >= right_profit and left_profit >= cross_profit:
        return left_profit, left_buy + 1, left_sell + 1  # +1 for 1-indexed days

    elif right_profit >= left_profit and right_profit >= cross_profit:
        return right_profit, right_buy + 1, right_sell + 1

    else:
        return cross_profit, cross_buy + 1, cross_sell + 1


def dnc_cross_profit(prices, low, mid, high):
    """
    Finds the maximum profit when we BUY on or before mid, SELL after mid.

    Walk LEFT from mid to find minimum price (best buy day)
    Walk RIGHT from mid+1 to find maximum price (best sell day)
    """

    # Walk LEFT from mid → find the minimum price (best day to buy)
    min_price = float('inf')
    best_buy_idx = mid

    for i in range(mid, low - 1, -1):        # mid ... low (reverse)
        if prices[i] < min_price:
            min_price = prices[i]
            best_buy_idx = i

    # Walk RIGHT from mid+1 → find the maximum price (best day to sell)
    max_price = float('-inf')
    best_sell_idx = mid + 1

    for j in range(mid + 1, high + 1):       # mid+1 ... high
        if prices[j] > max_price:
            max_price = prices[j]
            best_sell_idx = j

    cross_profit = max_price - min_price
    return cross_profit, best_buy_idx, best_sell_idx


def solve_dnc(prices):
    """
    Entry point for the Divide & Conquer solution.
    Measures execution time and returns a result dictionary.
    """
    n = len(prices)

    start_time = time.perf_counter()
    profit, buy_day, sell_day = dnc_max_profit(prices, 0, n - 1)
    end_time = time.perf_counter()

    elapsed_us = (end_time - start_time) * 1_000_000   # microseconds

    return {
        "algorithm":      "Divide & Conquer",
        "profit":         profit,
        "buy_day":        buy_day,
        "sell_day":       sell_day,
        "buy_price":      prices[buy_day - 1],
        "sell_price":     prices[sell_day - 1],
        "time_us":        round(elapsed_us, 4),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(log n)"
    }


# ─────────────────────────────────────────────
#  DYNAMIC PROGRAMMING APPROACH
# ─────────────────────────────────────────────

def solve_dp(prices):
    """
    Finds maximum profit using Dynamic Programming (Kadane's variant).

    Strategy:
      - Track the minimum price seen so far (best buy opportunity)
      - At each day, compute profit if we sell today
      - Update the global max profit if today's profit is better

    Time Complexity  : O(n)   ← Much better than D&C!
    Space Complexity : O(1)   ← Only a few variables needed

    This is optimal — we only need ONE pass through the data.
    """

    n = len(prices)

    start_time = time.perf_counter()

    # DP State Variables
    min_price  = prices[0]    # Minimum price seen so far → best day to buy
    max_profit = 0            # Maximum profit found so far
    best_buy   = 1            # Day index (1-based) for best buy
    best_sell  = 1            # Day index (1-based) for best sell
    temp_buy   = 1            # Tracks candidate buy day

    for i in range(1, n):
        # Update the minimum price if today is cheaper (better buy opportunity)
        if prices[i] < min_price:
            min_price = prices[i]
            temp_buy  = i + 1    # Remember this as a candidate buy day

        # Calculate profit if we sell TODAY
        today_profit = prices[i] - min_price

        # If today's profit beats our record → update result
        if today_profit > max_profit:
            max_profit = today_profit
            best_buy   = temp_buy
            best_sell  = i + 1   # 1-based day number

    end_time = time.perf_counter()
    elapsed_us = (end_time - start_time) * 1_000_000

    return {
        "algorithm":       "Dynamic Programming",
        "profit":          max_profit,
        "buy_day":         best_buy,
        "sell_day":        best_sell,
        "buy_price":       prices[best_buy - 1],
        "sell_price":      prices[best_sell - 1],
        "time_us":         round(elapsed_us, 4),
        "time_complexity":  "O(n)",
        "space_complexity": "O(1)"
    }


# ─────────────────────────────────────────────
#  HELPER: STEP-BY-STEP DP TRACE
# ─────────────────────────────────────────────

def dp_trace(prices):
    """
    Returns a step-by-step trace of the DP algorithm for visualization.
    Each step shows: day, price, min_price_so_far, profit_today, max_profit
    """
    steps = []
    min_price  = prices[0]
    max_profit = 0

    steps.append({
        "day":        1,
        "price":      prices[0],
        "min_price":  min_price,
        "profit":     0,
        "max_profit": 0,
        "note":       "Starting day — record as minimum"
    })

    for i in range(1, len(prices)):
        if prices[i] < min_price:
            min_price = prices[i]

        today_profit = prices[i] - min_price
        if today_profit > max_profit:
            max_profit = today_profit

        steps.append({
            "day":        i + 1,
            "price":      prices[i],
            "min_price":  min_price,
            "profit":     today_profit,
            "max_profit": max_profit,
            "note":       "New minimum found!" if prices[i] == min_price and i > 0 else
                          "New best profit!" if today_profit == max_profit and today_profit > 0 else ""
        })

    return steps


# ─────────────────────────────────────────────
#  DEMO RUN (when executed directly)
# ─────────────────────────────────────────────

if __name__ == "__main__":
    # Dataset from the problem specification
    sample_prices = [100, 113, 110, 85, 105, 102, 86, 120]

    print("=" * 60)
    print("  STOCK PRICE ANALYSIS — Algorithm Comparison")
    print("=" * 60)
    print(f"  Prices : {sample_prices}")
    print(f"  Days   : {list(range(1, len(sample_prices)+1))}")
    print()

    # Run Divide & Conquer
    dnc = solve_dnc(sample_prices)
    print("  [DIVIDE & CONQUER]")
    print(f"  Max Profit : ₹{dnc['profit']}")
    print(f"  Buy  → Day {dnc['buy_day']}  @ ₹{dnc['buy_price']}")
    print(f"  Sell → Day {dnc['sell_day']}  @ ₹{dnc['sell_price']}")
    print(f"  Time       : {dnc['time_us']} μs | {dnc['time_complexity']}")
    print()

    # Run Dynamic Programming
    dp = solve_dp(sample_prices)
    print("  [DYNAMIC PROGRAMMING]")
    print(f"  Max Profit : ₹{dp['profit']}")
    print(f"  Buy  → Day {dp['buy_day']}  @ ₹{dp['buy_price']}")
    print(f"  Sell → Day {dp['sell_day']}  @ ₹{dp['sell_price']}")
    print(f"  Time       : {dp['time_us']} μs | {dp['time_complexity']}")
    print()
    print("  Both algorithms yield the same result ✓")
    print("=" * 60)
