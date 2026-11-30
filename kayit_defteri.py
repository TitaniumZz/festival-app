# Festival Lineup Tracker
# A simple program for adding, viewing, searching, and reviewing festival performances.

performances = []


def add_performance():
    print("\n--- Add a Performance ---")
    band_name = input("Band name: ").strip()
    stage = input("Stage: ").strip()
    date = input("Date (e.g. 30/11/2026): ").strip()
    start_time = input("Start time (e.g. 20:30): ").strip()

    if not band_name or not stage or not date or not start_time:
        print("Please fill in all text fields.")
        return

    try:
        duration = int(input("Performance duration (minutes): "))
        ticket_price = float(input("Ticket price (TRY): "))
        if duration <= 0 or ticket_price < 0:
            print("Duration must be greater than 0 and ticket price cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid number for duration and ticket price.")
        return

    performance = {
        "band_name": band_name,
        "stage": stage,
        "date": date,
        "start_time": start_time,
        "duration": duration,
        "ticket_price": ticket_price
    }

    performances.append(performance)
    print(f"{band_name} has been added successfully!")


def view_performances():
    print("\n--- Festival Lineup ---")

    if not performances:
        print("There are no performances yet. Add one first.")
        return

    for number, performance in enumerate(performances, start=1):
        print(f"\nPerformance {number}")
        print(f"Band: {performance['band_name']}")
        print(f"Stage: {performance['stage']}")
        print(f"Date: {performance['date']}")
        print(f"Start time: {performance['start_time']}")
        print(f"Duration: {performance['duration']} minutes")
        print(f"Ticket price: {performance['ticket_price']:.2f} TRY")


def search_performance():
    print("\n--- Search Performances ---")

    if not performances:
        print("There are no performances to search yet.")
        return

    search_term = input("Enter a band name or stage: ").strip().lower()

    if not search_term:
        print("Please enter a search term.")
        return

    matches = []
    for performance in performances:
        if (search_term in performance["band_name"].lower()
                or search_term in performance["stage"].lower()):
            matches.append(performance)

    if matches:
        print(f"\nFound {len(matches)} matching performance(s):")
        for performance in matches:
            print(
                f"{performance['band_name']} | {performance['stage']} | "
                f"{performance['date']} at {performance['start_time']} | "
                f"{performance['duration']} minutes | "
                f"{performance['ticket_price']:.2f} TRY"
            )
    else:
        print("No matching performances found.")


def show_statistics():
    print("\n--- Festival Statistics ---")

    if not performances:
        print("There are no performances to calculate statistics for yet.")
        return

    total_performances = len(performances)
    total_duration = sum(p["duration"] for p in performances)
    average_duration = total_duration / total_performances
    highest_price = max(p["ticket_price"] for p in performances)

    print(f"Number of performances: {total_performances}")
    print(f"Total performance time: {total_duration} minutes")
    print(f"Average performance duration: {average_duration:.1f} minutes")
    print(f"Highest ticket price: {highest_price:.2f} TRY")


def main_menu():
    while True:
        print("\n========== FESTIVAL LINEUP TRACKER ==========")
        print("1. Add a performance")
        print("2. View all performances")
        print("3. Search by band name or stage")
        print("4. Show festival statistics")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_performance()
        elif choice == "2":
            view_performances()
        elif choice == "3":
            search_performance()
        elif choice == "4":
            show_statistics()
        elif choice == "5":
            print("Thanks for using Festival Lineup Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main_menu()
