
RED = "\033[91m"
DARK_RED = "\033[31m"
WHITE = "\033[97m"
GRAY = "\033[90m"
RESET = "\033[0m"
BOLD = "\033[1m"


def display_banner():
    logo = r"""
PPPP   OOO   RRRR  TTTTT   000   4   4   000    1
P   P O   O  R   R   T    0   0  4   4  0   0  11
PPPP  O   O  RRRR    T    0   0  44444  0   0   1
P     O   O  R R     T    0   0      4  0   0   1
P      OOO   R  RR   T     000       4   000  11111
"""

    print(RED + BOLD + logo + RESET);

def display_target(target, port):
    print()
    print(RED + BOLD + "  [ TARGET INFORMATION ]" + RESET)
    print(GRAY + "  ----------------------------------------------" + RESET)
    print(f"  {WHITE}Target IP   :{RESET} {target}")
    print(f"  {WHITE}Target Port :{RESET} {port}")
    print(GRAY + "  ----------------------------------------------" + RESET)


def display_result(status):
    print()
    print(RED + BOLD + "  [ SCAN RESULT ]" + RESET)
    print(GRAY + "  ----------------------------------------------" + RESET)
    print(f"  {WHITE}Status :{RESET} {status}")
    print(GRAY + "  ----------------------------------------------" + RESET)


def display_footer():
    print()
    print(RED + "==================================================" + RESET)
    print(WHITE + BOLD + "               PORT0401 - END" + RESET)
    print(RED + "==================================================" + RESET)
