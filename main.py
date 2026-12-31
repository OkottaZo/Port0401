import menu
import portcheck

def main():
    
    menu.display_banner()

    target, port = portcheck.get_target()

    menu.display_target(target,port)

    result = portcheck.check_port(target, port)

    if result == 0:
        status = "OPEN"
    else:
        status = "CONNECTION FAILED"

    menu.display_result(status)

    menu.display_footer()


if __name__ == "__main__":
    main()