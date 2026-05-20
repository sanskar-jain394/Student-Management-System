from operations import load_data


def show_analytics():

    students = load_data()

    if not students:
        print("No Data Found")
        return

    highest = students[0]
    lowest = students[0]

    for s in students:

        avg = (s["marks1"] + s["marks2"] + s["marks3"]) / 3

        print(f'{s["name"]} Average = {avg}')

        highest_avg = (
            highest["marks1"] +
            highest["marks2"] +
            highest["marks3"]
        ) / 3

        lowest_avg = (
            lowest["marks1"] +
            lowest["marks2"] +
            lowest["marks3"]
        ) / 3

        if avg > highest_avg:
            highest = s

        if avg < lowest_avg:
            lowest = s

    print("\nHighest Scorer:", highest["name"])
    print("Lowest Scorer:", lowest["name"])