VALID_DEFECTS = {"bedre", "plaisa"}
VALID_CRITICALITY = {"kritiska", "videja", "zema"}
VALID_ROAD_CLASSES = {"A", "B", "C", "D", "E"}


def normalize_text(value):
    if value is None:
        return ""
    value = value.strip().lower()
    replacements = {
        "ā": "a",
        "ē": "e",
        "ī": "i",
        "ū": "u",
        "ļ": "l",
        "ķ": "k",
        "ģ": "g",
        "ņ": "n",
        "č": "c",
        "š": "s",
        "ž": "z",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def normalize_defect(value):
    value = normalize_text(value)
    aliases = {
        "bedre": "bedre",
        "bedres": "bedre",
        "pothole": "bedre",
        "plaisa": "plaisa",
        "plaisa": "plaisa",
        "plaisas": "plaisa",
        "crack": "plaisa",
    }
    return aliases.get(value, value)


def normalize_criticality(value):
    value = normalize_text(value)
    aliases = {
        "kritiska": "kritiska",
        "kritiska": "kritiska",
        "kritisks": "kritiska",
        "augsts": "kritiska",
        "augsta": "kritiska",
        "high": "kritiska",
        "videja": "videja",
        "videjs": "videja",
        "videja pakape": "videja",
        "medium": "videja",
        "zema": "zema",
        "zems": "zema",
        "low": "zema",
    }
    return aliases.get(value, value)


def normalize_road_class(value):
    value = normalize_text(value)
    junk = [
        "kategorijas cels",
        "kategorijas cels",
        "kategorijas celš",
        "kategorijas cela",
        "kategorija",
        "kategorijas",
        "klases cels",
        "klases cela",
        "klases ceļs",
        "klases",
        "klase",
        "cels",
        "cela",
        "ceļs",
        "cels",
        "cels.",
    ]
    for item in junk:
        value = value.replace(item, " ")
    value = value.strip().upper()

    if value in VALID_ROAD_CLASSES:
        return value

    for ch in value:
        if ch in VALID_ROAD_CLASSES:
            return ch

    return value


class InputError(ValueError):
    pass


def validate_inputs(defect_type, criticality, road_class):
    if defect_type not in VALID_DEFECTS:
        raise InputError("Neatbalstits defekta veids: {}".format(defect_type))
    if criticality not in VALID_CRITICALITY:
        raise InputError("Neatbalstits defekta kritiskums: {}".format(criticality))
    if road_class not in VALID_ROAD_CLASSES:
        raise InputError("Neatbalstita cela klase: {}".format(road_class))


def evaluate_rule(defect_type, criticality, road_class):
    defect_type = normalize_defect(defect_type)
    criticality = normalize_criticality(criticality)
    road_class = normalize_road_class(road_class)

    validate_inputs(defect_type, criticality, road_class)

    if defect_type == "bedre":
        if criticality == "kritiska":
            if road_class == "A":
                return {
                    "prioritate": "augsta",
                    "riciba": "tuliteja apstrade",
                    "termins": "1 diennakts",
                    "atsauce": "MK noteikumi Nr. 26, 1. pielikums, 3. punkts",
                }
            elif road_class == "B":
                return {
                    "prioritate": "augsta",
                    "riciba": "tuliteja apstrade",
                    "termins": "5 diennaktis",
                    "atsauce": "MK noteikumi Nr. 26, 1. pielikums, 3. punkts",
                }
            elif road_class == "C":
                return {
                    "prioritate": "augsta",
                    "riciba": "planot steidzami",
                    "termins": "1 nedela",
                    "atsauce": "MK noteikumi Nr. 26, 1. pielikums, 3. punkts",
                }
            elif road_class == "D":
                return {
                    "prioritate": "videja",
                    "riciba": "planot steidzami",
                    "termins": "2 nedelas",
                    "atsauce": "MK noteikumi Nr. 26, 1. pielikums, 3. punkts",
                }
            elif road_class == "E":
                return {
                    "prioritate": "videja",
                    "riciba": "planot remontu",
                    "termins": "1 menesis",
                    "atsauce": "MK noteikumi Nr. 26, 1. pielikums, 3. punkts",
                }

        elif criticality == "videja":
            if road_class == "A":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "3 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "B":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "7 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "C":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "14 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "D":
                return {"prioritate": "zema", "riciba": "planot remontu", "termins": "21 diena", "atsauce": "Prototipa noteikums"}
            elif road_class == "E":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}

        elif criticality == "zema":
            if road_class == "A":
                return {"prioritate": "videja", "riciba": "monitorēt", "termins": "7 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "B":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "14 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "C":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "14 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "D":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "E":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}

    elif defect_type == "plaisa":
        if criticality == "kritiska":
            if road_class == "A":
                return {"prioritate": "augsta", "riciba": "planot steidzami", "termins": "3 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "B":
                return {"prioritate": "augsta", "riciba": "planot steidzami", "termins": "7 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "C":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "14 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "D":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "21 diena", "atsauce": "Prototipa noteikums"}
            elif road_class == "E":
                return {"prioritate": "zema", "riciba": "planot remontu", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}

        elif criticality == "videja":
            if road_class == "A":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "7 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "B":
                return {"prioritate": "videja", "riciba": "planot remontu", "termins": "14 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "C":
                return {"prioritate": "zema", "riciba": "monitorēt un planot remontu", "termins": "21 diena", "atsauce": "Prototipa noteikums"}
            elif road_class == "D":
                return {"prioritate": "zema", "riciba": "monitorēt un planot remontu", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}
            elif road_class == "E":
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}

        elif criticality == "zema":
            if road_class in VALID_ROAD_CLASSES:
                return {"prioritate": "zema", "riciba": "monitorēt", "termins": "30 dienas", "atsauce": "Prototipa noteikums"}

    return {
        "prioritate": "nav noteikta",
        "riciba": "nepieciesama manuala izvertesana",
        "termins": "nav noteikts",
        "atsauce": "Noklusejuma noteikums",
    }


def pretty_print(result):
    print("\nLikumu modula rezultats")
    print("-" * 30)
    print("Prioritate: {}".format(result["prioritate"]))
    print("Riciba: {}".format(result["riciba"]))
    print("Termins: {}".format(result["termins"]))
    print("Atsauce: {}".format(result["atsauce"]))


def main():
    print("Celu uzturesanas likumu modula prototips")
    print("Atbalstitie defekti: bedre, plaisa")
    print("Atbalstitie kritiskumi: kritiska/augsta, videja, zema")
    print("Atbalstitas cela klases: A, B, C, D, E")

    defect_type = input("Ievadi defekta veidu: ")
    criticality = input("Ievadi defekta kritiskumu: ")
    road_class = input("Ievadi cela klasi: ")

    try:
        result = evaluate_rule(defect_type, criticality, road_class)
        pretty_print(result)
    except InputError as exc:
        print("Kluda: {}".format(exc))


if __name__ == "__main__":
    main()
