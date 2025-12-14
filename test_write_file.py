from functions.write_file import write_file


def main():
    message = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(message)
    message = write_file(
        "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
    )
    print(message)
    message = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(message)


main()
