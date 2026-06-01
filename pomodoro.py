import time
import sys

# basic pomodoro timer. 25 min work, 5 min break, long break every 4 rounds.


def countdown(minutes, label):
    # this counts down and shows the time on one line
    seconds = int(minutes * 60)
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        # the \r keeps it printing on the same line
        print(f"\r{label}: {mins:02d}:{secs:02d} ", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print(f"\r{label}: done!        ")
    print("\a", end="")  # this rings the terminal bell


def main():
    # i can pass my own times in the args if i want to test it fast
    work = float(sys.argv[1]) if len(sys.argv) > 1 else 25
    short = float(sys.argv[2]) if len(sys.argv) > 2 else 5
    long_break = float(sys.argv[3]) if len(sys.argv) > 3 else 15

    print("pomodoro timer (ctrl+c to stop)\n")
    round_num = 0
    try:
        while True:
            round_num += 1
            print(f"-- round {round_num}: focus time --")
            countdown(work, "work")

            # every 4th round i take a long break
            if round_num % 4 == 0:
                print("-- long break, you earned it --")
                countdown(long_break, "break")
            else:
                print("-- short break --")
                countdown(short, "break")
    except KeyboardInterrupt:
        # ctrl+c stops it and tells me how many rounds i did
        print(f"\nstopped after {round_num} rounds. nice work.")


if __name__ == "__main__":
    main()
