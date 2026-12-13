import os

filename1 = 'hello.txt'
filename2 = 'goodbye.txt'

def make_hello():
    if os.path.isfile(filename1):
        return
    else:
        with open(filename1, 'w') as file:
            print(f"I'm creating a file named {filename1}!")
            file.write("hello!")
        return

def make_goodbye():
    if not os.path.isfile(filename1):
        make_hello()
        make_goodbye()
        return
    if not os.path.isfile(filename2):
        with open(filename1, 'r') as file1:
            text = file1.read()
        with open(filename2, 'w') as file2:
            print(f"I'm creating a file named {filename2}")
            file2.write(text + ' goodbye!')
        return
    if os.path.getmtime(filename2) < os.path.getmtime(filename1):
        print(f"I'm deleting a file named {filename2}")
        os.remove(filename2)                  
        make_goodbye()
    return

def main():
    make_goodbye()
    with open(filename2, 'r') as file:
        print(f'{filename2} reads: ' + file.read()) 
    make_goodbye()
    with open(filename2, 'r') as file:
        print(f'{filename2} reads: ' + file.read()) 
    with open(filename1, 'w') as file:
        file.write('hello!!')
    make_goodbye()
    with open(filename2, 'r') as file:
        print(f'{filename2} reads: ' + file.read())      

main()