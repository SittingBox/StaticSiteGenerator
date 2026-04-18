import shutil
import os
import sys
from copystatic import copystatic
from generate_page import generate_pages_recursive

def main(): 
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    if os.path.exists("./docs"):
        shutil.rmtree("./docs")
    copystatic("./static", "./docs")
    generate_pages_recursive("./content", "./docs", basepath)

main()
