import shutil
import os
from copystatic import copystatic
from generate_page import generate_pages_recursive

def main(): 
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    copystatic("./static", "./public")
    generate_pages_recursive("./content", "./public")

main()
