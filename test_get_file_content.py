from functions.get_file_content import get_file_content


def main():
    text = get_file_content("calculator", "main.py")
    print(text)
    text = get_file_content("calculator", "pkg/calculator.py")
    print(text)
    text = get_file_content("calculator", "/bin/cat")
    print(text)
    text = get_file_content("calculator", "pkg/does_not_exist.py")
    print(text)


main()
