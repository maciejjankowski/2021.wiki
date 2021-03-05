from os import listdir

sort_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

def order_function(el):
    try:
        return sort_order.index(el.replace('.md',''))
    except ValueError:
        return 0

def check_file(file):
    a = file[0:file.index('.')] in sort_order 
    b = file.endswith('.md')
    return a and b

def main():
    files = listdir('.')
    for file in sorted([file for file in files if check_file(file)], key=order_function):
        with open(file, "r") as f:
            line = f.readline()
            text = line[0:line.index('[[')]
            tags_pre = line.split("[[")
            for tag in tags_pre:
                tag_name = tag.replace(']]')
                with open(tag_name + '.md', 'a') as fo:
                    fo.write(text)


if __name__=='__main__':
    main()