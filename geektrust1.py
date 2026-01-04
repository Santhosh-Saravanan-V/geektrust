import sys

# ------------------ DISTANCE MAP ------------------

DISTANCE = {
    "CHN": 0, "SLM": 350, "BLR": 550, "KRN": 900, "HYB": 2000,
    "NGP": 2400, "ITJ": 2700, "BPL": 2800, "AGA": 2500, "NDL": 2700,
    "TVC": 0, "SRR": 300, "MAQ": 600, "MAO": 1000, "PNE": 1400,
    "PTA": 3800, "NJP": 4200, "GHY": 4700
}

HYB_DISTANCE = DISTANCE["HYB"]

# ------------------ INPUT PARSER ------------------

def parse_input():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    train_a = lines[0].split()
    train_b = lines[1].split()
    return train_a, train_b

# ------------------ FILTER BOGIES ------------------

def bogies_after_hyb(train):
    # Skip TRAIN_A / TRAIN_B and ENGINE
    bogies = train[2:]
    return [b for b in bogies if DISTANCE[b] > HYB_DISTANCE]

# ------------------ MAIN LOGIC ------------------

def main():
    train_a, train_b = parse_input()

    a_bogies = bogies_after_hyb(train_a)
    b_bogies = bogies_after_hyb(train_b)

    # Arrival output
    print("ARRIVAL TRAIN_A ENGINE", *a_bogies)
    print("ARRIVAL TRAIN_B ENGINE", *b_bogies)

    merged = a_bogies + b_bogies

    if not merged:
        print("JOURNEY_ENDED")
        return

    # Sort by descending distance from HYB
    merged.sort(key=lambda x: DISTANCE[x], reverse=True)

    print("DEPARTURE TRAIN_AB ENGINE ENGINE", *merged)

# ------------------ ENTRY POINT ------------------

if __name__ == "__main__":
    main()
