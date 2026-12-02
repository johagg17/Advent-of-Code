import os

if __name__=="__main__":
    file = "2026/day1/day1.txt"
    dict_ = {}
    with open(file) as f:
        for row in f:
            value = int(row.replace("\n", ""))
            if value not in dict_:
                dict_[value] = 0
            dict_[value] = dict_[value] + 1
    top_three = sorted(dict_.items(), key=lambda x: x[1], reverse=True)[:3]
    least_three = sorted(dict_.items(), key=lambda x: x[1])[:3]
    print("Part1....:")
    print("Top three: ", top_three)
    print("Multiplied: ", top_three[0][0] * top_three[1][0] * top_three[2][0])
    print("Part2...:")
    print("Least three: ", least_three)
    print("Multiplied: ", least_three[0][0] * least_three[1][0] * least_three[2][0])