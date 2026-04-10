import sys

def error_exit(message):
    print(message, file=sys.stderr)
    exit(84)

def parse_csv(file):
    tuples = []
    try:
        with open(file, 'r') as f:
            lines = f.readlines()
    except OSError:
        error_exit("Error: cannot open file")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split(';')
        if len(parts) != 2:
            error_exit("Error: invalid csv format")
        try:
            vol = float(parts[0])
            ph = float(parts[1])
        except ValueError:
            if line.lower() == "vol;ph":
                continue
            error_exit("Error: invalid csv values")
        tuples.append((vol, ph))
    if len(tuples) < 3:
        error_exit("Error: not enough points")
    return tuples

def variation(p1, p2):
    x0 = p1[0]
    f0 = p1[1]
    x1 = p2[0]
    f1 = p2[1]
    if x1 == x0:
        error_exit("Error: duplicated volume value")
    var = (f1 - f0) / (x1 - x0)
    return var

def derivative(points):
    derivatives = []
    for i in range(1, len(points) - 1):
        x_prev = points[i - 1][0]
        x_curr = points[i][0]
        x_next = points[i + 1][0]
        if x_next == x_prev:
            error_exit("Error: invalid abscissas")
        var1 = variation(points[i - 1], points[i])
        var2 = variation(points[i], points[i + 1])
        w1 = (x_next - x_curr) / (x_next - x_prev)
        w2 = (x_curr - x_prev) / (x_next - x_prev)
        derivative_value = w1 * var1 + w2 * var2
        derivatives.append((points[i][0], derivative_value))
    return derivatives

def second_derivative(points):
    return derivative(derivative(points))

def interpolate(second_derivs, center):
    result = []
    if len(second_derivs) < 3:
        error_exit("Error: not enough second derivative points")
    center_index = min(
        range(len(second_derivs)),
        key=lambda i: abs(second_derivs[i][0] - center)
    )
    if center_index == 0 or center_index == len(second_derivs) - 1:
        error_exit("Error: interpolation bounds unavailable")
    start = second_derivs[center_index - 1][0]
    end = second_derivs[center_index + 1][0]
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
    if not result:
        error_exit("Error: interpolation failed")
    return result

def find_equivalence_point(interpolated):
    for i in range(len(interpolated) - 1):
        vol1 = interpolated[i][0]
        first_value = interpolated[i][1]
        vol2 = interpolated[i + 1][0]
        second_value = interpolated[i + 1][1]
        if first_value == 0:
            return round(vol1, 1)
        if second_value == 0:
            return round(vol2, 1)
        if first_value * second_value < 0:
            ratio = first_value / (first_value - second_value)
            true_vol = vol1 + ratio * (vol2 - vol1)
            return round(true_vol, 1)
    return round(interpolated[len(interpolated) // 2][0], 1)

def find_closest_equivalence_point(derivatives):
    max_point = max(derivatives, key=lambda p: p[1])
    return round(max_point[0], 1)

def usage():
    with open("README/usage.txt", "r") as file:
        print(file.read(), file=sys.stderr)

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        usage()
        exit(0)
    if len(sys.argv) != 2:
        error_exit("Error: invalid arguments")
    file = sys.argv[1]
    points = parse_csv(file)
    derivatives = derivative(points)
    closest_equivalence = find_closest_equivalence_point(derivatives)
    second_derivs = second_derivative(points)
    interpolated = interpolate(second_derivs, closest_equivalence)
    true_equivalence = find_equivalence_point(interpolated)
    print("Derivative:")
    for vol, der in derivatives:
        print(f"{vol:.1f} ml -> {der:.2f}")
    print()
    print(f"Equivalence point at {closest_equivalence:.1f} ml")
    print()
    print("Second derivative:")
    for vol, der2 in second_derivs:
        print(f"{vol:.1f} ml -> {der2:.2f}")
    print()
    print("Second derivative estimated:")
    for vol, est in interpolated:
        print(f"{vol:.1f} ml -> {est:.2f}")
    print()
    print(f"Equivalence point at {true_equivalence:.1f} ml")
    exit(0)

main()
