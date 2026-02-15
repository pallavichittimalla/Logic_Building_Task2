# Problem 4: Count Products Above 1000

def count_above_threshold(prices):
    count = 0
    for price in prices:
        if price > 1000:
            count += 1
    print("Products above 1000:", count)

if __name__ == "__main__":
    prices = [450, 1200, 899, 1500, 300]
    count_above_threshold(prices)
