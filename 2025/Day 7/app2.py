def index():
    with open("test.txt", "r") as f:
        rows = f.read().splitlines()
    
    start_col = rows[0].index("S")

    beams = {start_col}
    split_count = 0

    for row in rows:
        new_beams = set()

        for b in beams:
            if b< 0 or b >= len(row):
                continue

            if row[b] == "^":

                split_count +=1
                new_beams.add(b -1)
                new_beams.add(b +1)
            else:
                new_beams.add(b)
        
        out = list(row)
        for b in beams:
            if 0 <= b <len(out):
                if out[b] != "^":
                    out[b] = "|"
        print("".join(out))

        beams = new_beams
    print ("total splits =", split_count)
    
   

index()
