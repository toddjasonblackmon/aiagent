from functions.get_file_content import get_file_content
from config import MAX_CHARS

def main():

    print('get_file_content("calculator", "lorem.txt")')
    lorem_content = get_file_content("calculator", "lorem.txt")
    print (f'len = {len(lorem_content)}')
    print (f'end = {lorem_content[-80:]}')

    print('get_file_content("calculator", "main.py")')
    print(get_file_content("calculator", "main.py"))

    print('\nget_file_content("calculator", "pkg/calculator.py")')
    print(get_file_content("calculator", "pkg/calculator.py"))

    print('\nget_file_content("calculator", "/bin/cat")')
    print(get_file_content("calculator", "/bin/cat"))

    print('\nget_file_content("calculator", "pkg/does_not_exist.py")')
    print(get_file_content("calculator", 'pkg/does_not_exist.py'))

if __name__ == "__main__":
    main()
