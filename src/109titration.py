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

def second_derivative(points):
    second_derivs = []
    for i in range(1, len(points) - 1):
        x0 = points[i-1][0]
        f0 = points[i-1][1]
        x1 = points[i][0]
        f1 = points[i][1]
        x2 = points[i+1][0]
        f2 = points[i+1][1]
        taux_avant = (f1 - f0) / (x1 - x0)
        taux_arriere = (f2 - f1) / (x2 - x1)
        secondee = 2 * (taux_arriere - taux_avant) / (x2 - x0)
        second_derivs.append((points[i][0], secondee))
    return second_derivs

def interpolate(second_derivs, center):
    result = []
    start = center - 1.0
    end = center + 1.0
    vol = start
    while vol <= end + 0.01:
        for i in range(len(second_derivs) - 1):
            x1 = second_derivs[i][0]
            x2 = second_derivs[i + 1][0]
            if x1 <= vol <= x2:
                y1 = second_derivs[i][1]
                y2 = second_derivs[i + 1][1]
                y = y1 + (y2 - y1) * (vol - x1) / (x2 - x1)
                result.append((vol, y))
                break
        vol = round(vol + 0.1, 1)
    return result

def find_equivalence_point(interpolated):
    for i in range(len(interpolated) - 1):
        vol1 = interpolated[i][0]
        first_value = interpolated[i][1]
        vol2 = interpolated[i + 1][0]
        second_value = interpolated[i + 1][1]
        if first_value > 0 and second_value < 0:
            ratio = first_value / (first_value - second_value)
            true_vol = vol1 + ratio * (vol2 - vol1)
            return round(true_vol, 1)
    return interpolated[len(interpolated) // 2][0]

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
