from token import Token

class Lexer:
    def __init__(self, regex):
        self.regex = regex
        self.position = 0

    def next_token(self):

        while self.position < len(self.regex):
            current = self.regex[self.position]

            if current in (' ', '\t'):
                self.position += 1
                continue

            self.position += 1

            if current == '{':
                return Token('LCBRA')
            elif current == '}':
                return Token('RCBRA')
            elif current == '(':
                return Token('LPAR')
            elif current == ')':
                return Token('RPAR')
            elif current == '[':
                return Token('LSBRA')
            elif current == ']':
                return Token('RSBRA')
            elif current == '|':
                return Token('PIPE')
            elif current.isalnum():
                return Token('SYMBOL', current)
            else:
                raise Exception(f"Unexpected character: {current}")

    
        