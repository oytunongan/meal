def main():
    respond = input("What time is it? ").strip().lower()
    output = convert(respond)
    if len(respond.split()) == 1:
        if 7 <= output <= 8:
            print("breakfast time")
        elif 12 <= output <= 13:
            print("lunch time")
        elif 18 <= output <= 19:
            print("dinner time")
    elif len(respond.split()) == 2:
        if respond.split()[1] == "a.m.":
            if 7 <= output <= 8:
                print("breakfast time")
        elif respond.split()[1] == "p.m.":
            if 6 <= output <= 7 or 18 <= output <= 19:
                print("dinner time")
            elif 12 <= output <= 13 or output == 1:
                print("lunch time")

def convert(time):
    if len(time.split()) == 1:
        hour, minute = time.split(":")
        return float((int(hour) + int(minute) / 60))
    elif len(time.split()) == 2:
        time = time.split()
        hour, minute = time[0].split(":")
        return float((int(hour) + int(minute) / 60))

if __name__ == "__main__":
    main()
