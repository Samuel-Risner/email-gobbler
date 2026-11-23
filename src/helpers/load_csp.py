from constants.my_paths import CSP_FILE


def load_csp() -> str:
    with open(CSP_FILE, "r") as d:
        return d.read().replace("\n", " ")