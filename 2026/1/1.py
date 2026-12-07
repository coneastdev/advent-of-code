def getData() -> list[str]:
    with open("./2026/1/input.txt", "r") as f:
        data = f.read()
        data = data.split("\n")
        return data

def getAverages(ids: list[str]) -> dict:
    results = {}
    

    for id in ids:
        if (id in results):
            results[id] += 1;
        else:
            results[id] = 1;

    return results

def getTopThree(averages: dict) -> list[int]:
    one: int | None = None
    oneid: str = ""
    two: int | None = None
    twoid: str = ""
    three: int | None = None
    threeid: str = ""

    for key, value in averages.items():
        id = int(value)
        
        if not one:
            one = id
            oneid = key
        else:
            if id > one:
                three = two
                threeid = twoid
                two = one
                twoid = oneid
                one = id
                oneid = key
            elif two:
                if id > two:
                    three = two
                    threeid = twoid
                    two = id
                    twoid = key
            elif three:
                if id > three:
                    three = id
                    threeid = key

    if not oneid.isdigit():
        one = 0
    if twoid.isdigit():
        two = 0
    if threeid.isdigit():
        three = 0

    return [int(oneid), int(twoid), int(threeid)]

def getBottomThree(averages: dict) -> list[int]:
    one: int | None = None
    oneid: str = ""
    two: int | None = None
    twoid: str = ""
    three: int | None = None
    threeid: str = ""

    for key, value in averages.items():
        id = int(value)
        
        if not one:
            one = id
            oneid = key
        else:
            if id < one:
                three = two
                threeid = twoid
                two = one
                twoid = oneid
                one = id
                oneid = key
            elif two:
                if id < two:
                    three = two
                    threeid = twoid
                    two = id
                    twoid = key
            elif three:
                if id < three:
                    three = id
                    threeid = key

    if not oneid.isdigit():
        one = 0
    if twoid.isdigit():
        two = 0
    if threeid.isdigit():
        three = 0

    return [int(oneid), int(twoid), int(threeid)]

def getTotal(top: list[int]) -> int:
    total = top[0]
    for index, num in enumerate(top):
        if index == 0:
            pass
        else:
            total = total * num
    return total

def partOne():
    data = getData()
    averages = getAverages(data)
    top = getTopThree(averages)
    print(top)
    total = getTotal(top)
    print(total)

def partTwo():
    data = getData()
    averages = getAverages(data)
    top = getBottomThree(averages)
    print(top)
    total = getTotal(top)
    print(total)


if __name__ == "__main__":
    partTwo()