"""Plan attendance for a single course using whole-number percentage targets."""


def plan(total, attended, target):
    if total <= 0 or not 0 <= attended <= total or not 1 <= target <= 100:
        raise ValueError("Check class counts and target percentage.")

    deficit = target * total - 100 * attended
    if deficit <= 0:
        return "can miss", -deficit // target
    if target == 100:
        return "unreachable", None

    # Each attended class increases both the numerator and denominator.
    gain = 100 - target
    return "must attend", (deficit + gain - 1) // gain


def read_number(prompt, low, high=None, default=None):
    while True:
        raw = input(prompt).strip()
        if not raw and default is not None:
            return default
        try:
            value = int(raw)
            if value >= low and (high is None or value <= high):
                return value
        except ValueError:
            pass
        bounds = f"from {low} to {high}" if high is not None else f"at least {low}"
        print(f"Enter a whole number {bounds}.")


def main():
    print("Student Attendance Planner")
    total = read_number("Classes held: ", 1)
    attended = read_number("Classes attended: ", 0, total)
    target = read_number("Target percentage [75]: ", 1, 100, 75)
    action, count = plan(total, attended, target)
    print(f"Current attendance: {attended}/{total} ({100 * attended / total:.2f}%)")
    if count is None:
        print("Past absences prevent reaching exactly 100% this term.")
    else:
        noun = "class" if count == 1 else "classes"
        print(f"Target: {target}%. You {action} {count} consecutive {noun}.")
        new_count = attended + count if action == "must attend" else attended
        print(f"Projected attendance: {new_count}/{total + count} "
              f"({100 * new_count / (total + count):.2f}%)")


if __name__ == "__main__":
    main()
