
import sys

def eligible(days):
    if days >= 0 and days <= 7:
        return "Eligible"
    else:
        return "Not Eligible"


if __name__ == "__main__":
    name = sys.argv[1]
    product = sys.argv[2]
    days = int(sys.argv[3])

    print("----- Product Return Details -----")
    print("Customer Name:", name)
    print("Product Name:", product)
    print("Days Since Delivery:", days)
    print("Return Eligibility:", eligible(days))