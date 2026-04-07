import sys

def parse_csv(file):
    tuples = []
    try :
        with open(file, 'r') as f:
            lines = f.readlines()
    except:
        exit(84)
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        parts = line.split(';')
        vol = float(parts[0])
        ph = float(parts[1])
        tuples.append((vol, ph))
    return tuples

def variation(p1, p2):
    x0 = p1[0]
    f0 = p1[1]
    x1 = p2[0]
    f1 = p2[1]
    var = (f1 - f0) / (x1 - x0)
    return var

def derivative(points):
    derivatives = []
    for i in range(1, len(points) - 1):
        var1 = variation(points[i - 1], points[i])
        var2 = variation(points[i], points[i + 1])
        derivative = (var1 + var2) / 2
        derivatives.append((points[i][0], derivative))
    return derivatives

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        print("USAGE")
        print("\t./109titration file")
        print()
        print("DESCRIPTION")
        print("\tfile\ta csv file containing \"vol;ph\" lines")
        exit(0)
    if len(sys.argv) != 2:
        exit(84)
    file = sys.argv[1]
    points = parse_csv(file)
    derivatives = derivative(points)
    print("Derivative:")
    for vol, der in derivatives:
        print(f"{vol:.2f} ml -> {der:.2f}")
    print()
    print("Equivalence point at  ml")
    print()
    print("Second derivative:")
    print()
    print("Second derivative estimated:")
    print()
    print("Equivalence point at  ml")
    exit(0)

main()
