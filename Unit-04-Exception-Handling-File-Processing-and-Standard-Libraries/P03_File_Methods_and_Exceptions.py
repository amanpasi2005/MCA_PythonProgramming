sample = open("sample.txt", "w")
sample.write("Python is easy\nFiles are useful\nPractice daily\nKeep learning\n")
sample.close()


def read_file(filename):
    file = None
    try:
        file = open(filename, "r")
    except FileNotFoundError:
        print("Error: file", filename, "was not found")
    except (PermissionError, IsADirectoryError):
        print("Error: no permission to open", filename)
    else:
        print("File name :", file.name)
        print("File mode :", file.mode)
        print("Position at start :", file.tell())

        print("\nread(10) :", file.read(10))
        print("Position now :", file.tell())

        file.seek(0)
        print("\nreadline() after seek(0) :", file.readline())

        file.seek(0)
        print("readlines() :", file.readlines())
        print("Position at end :", file.tell())

        file.seek(7)
        print("\nread(7) after seek(7) :", file.read(7))
    finally:
        if file is not None:
            file.close()
        print("Finished working with", filename, "\n")


read_file("sample.txt")
read_file("missing.txt")
read_file(".")
