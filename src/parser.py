from ast import ASTNode
from lexer import Lexer

class Parser:
    def __init__(self, regex):
        self.lexer = Lexer(regex)
        self.current = self.lexer.next_token()

    def parse(self):
        return self.regular()
    
    def regular(self):
        node = ASTNode("regular")
        node.add(self.alternative())
        return node
    
    def alternative(self):
        node = ASTNode("alternative")
        node.add(self.sequence())
        while self.current and self.current.type == 'PIPE':
            token = self.consum('PIPE')
            node.add(ASTNode(f'{token}', token))
            node.add(self.sequence())
        return node

    def sequence(self):
        node = ASTNode("sequence")
        while self.current and self.current.type not in ('PIPE', 'RCBRA', 'RPAR', 'RSBRA'):
            node.add(self.element())
        return node

    def element(self):
        node = ASTNode("element")
        if not self.current:
            raise Exception("Unexpected end of input in element")

        if self.current.type == 'LCBRA':
            token = self.consum('LCBRA')
            node.add(ASTNode(f'{token}', token))
            node.add(self.regular())
            token = self.consum('RCBRA')
            node.add(ASTNode(f'{token}', token))
            return node
        elif self.current.type == 'LSBRA':
            token = self.consum('LSBRA')
            node.add(ASTNode(f'{token}', token))
            node.add(self.regular())
            token = self.consum('RSBRA')
            node.add(ASTNode(f'{token}', token))
            return node
        elif self.current.type == 'LPAR':
            token = self.consum('LPAR')
            node.add(ASTNode(f'{token}', token))
            node.add(self.regular())
            token = self.consum('RPAR')
            node.add(ASTNode(f'{token}', token))
            return node
        elif self.current.type == 'SYMBOL':
            token = self.consum('SYMBOL')
            node.add(ASTNode(f'{token}', token))
            return node
        else:
            raise Exception(f"Unexpected token {self.current.type}")

    def consum(self, expected=None):
        if self.current and self.current.type == expected:
            token = self.current
            self.current = self.lexer.next_token()
            return token
        raise Exception(f"Expected {expected}, but got {self.current}")
