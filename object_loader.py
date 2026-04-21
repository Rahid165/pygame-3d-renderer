def load_obj(filename):
    vs = []
    fs = []

    with open(filename, "r") as f:
        for line in f:
            parts = line.strip().split()

            if not parts:
                continue

            if parts[0] == "v":
                x, y, z = map(float, parts[1:])
                vs.append((x, y, z))

            elif parts[0] == "f":
                face = [int(p.split("/")[0]) - 1 for p in parts[1:]]
                fs.append(face)

    return vs, fs