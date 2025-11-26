class FileInfo:
    def __init__(self, filename):
        self.filename = filename
        self.content = []
    
    def read_and_count(self):
        with open(self.filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            self.line_count = len(lines)
            self.content = ''.join(lines).strip()

files = ['1.txt', '2.txt', '3.txt']
file_infos = [FileInfo(filename) for filename in files]

for fi in file_infos:
    fi.read_and_count()

sorted_file_infos = sorted(file_infos, key=lambda x: x.line_count)

with open('4.txt', 'w', encoding='utf-8') as out_file:
    for fi in sorted_file_infos:
        out_file.write(f"{fi.filename}\n")
        out_file.write(f"{fi.line_count}\n")
        out_file.write(fi.content.strip())
        out_file.write("\n\n")