import re
from collections import Counter

def analyze_gigs(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    gigs_by_category = {}
    # The data starts from line 6
    for line in lines[6:]:
        if not line.strip():
            continue
        parts = [p.strip() for p in line.split('|')]
        if len(parts) < 10:
            continue

        try:
            category = parts[5]
            price = int(parts[2])
            location = parts[7]
        except (ValueError, IndexError):
            continue

        if category not in gigs_by_category:
            gigs_by_category[category] = {
                'gigs': [],
                'prices': [],
                'locations': []
            }
        gigs_by_category[category]['gigs'].append(line)
        gigs_by_category[category]['prices'].append(price)
        gigs_by_category[category]['locations'].append(location)

    print("Fiverr Gigs Analysis by Category:")
    print("===================================")

    for category, data in gigs_by_category.items():
        num_gigs = len(data['gigs'])
        prices = data['prices']
        locations = data['locations']

        min_price = min(prices) if prices else 0
        max_price = max(prices) if prices else 0
        avg_price = sum(prices) / len(prices) if prices else 0

        location_counts = Counter(locations)
        top_3_locations = location_counts.most_common(3)

        print(f"\nCategory: {category}")
        print(f"-----------------------------------")
        print(f"  - Number of Gigs: {num_gigs}")
        print(f"  - Price Range: ${min_price} - ${max_price}")
        print(f"  - Average Price: ${avg_price:.2f}")
        print(f"  - Top 3 Seller Locations:")
        for loc, count in top_3_locations:
            print(f"    - {loc}: {count} gigs")

if __name__ == '__main__':
    analyze_gigs('/home/harling/github/Fiverr-Research/Analysis.txt')
