from parser import Parser
from generator import NkaGenerator

if __name__ == "__main__":
    vyraz = input("Enter regular expression: ")
    parser = Parser(vyraz)
    ast = parser.parse()

    print("Derivation Tree:")
    ast.print_tree()

    nka = NkaGenerator(ast)
    nka.generate()
    # print(nfa.transitions)
    nka.create_nka_file()
    