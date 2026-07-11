from ast import ASTNode
from token import Token

class NkaGenerator:
    def __init__(self, ast):
        self.ast = ast
        self.state_counter = 0
        self.transitions = {}
        self.start_state = self.new_state()
        self.accept_states = set()

    def new_state(self):
        state = self.state_counter
        self.state_counter += 1
        # print(state)
        return state
    
    def generate(self):
        start, end = self._build(self.ast)
        self.start_state = start
        self.accept_states.add(end)

    def _build(self, node):
        if node is None:
            return None
        # print(f'{node.token}' if node.token else node.value)
        if node.token and node.token.type == 'SYMBOL':
            start = self.new_state()
            end = self.new_state()
            symbol = node.token.value
            if start not in self.transitions:
                self.transitions[start] = {}
            self.transitions[start][symbol] = [end]
            return start, end
        elif node.value == 'sequence':
            start, current = self._build(node.children[0])
            for child in node.children[1:]:
                next_start, next_end = self._build(child)
                if current not in self.transitions:
                    self.transitions[current] = {}
                self.transitions[current][''] = [next_start]
                current = next_end
            return start, current
        elif node.value == 'alternative':
            start = self.new_state()
            end = self.new_state()

            
            for child in node.children:
                if child.token and child.token.type == 'PIPE':
                    continue
                child_start, child_end = self._build(child)
                if start not in self.transitions:
                    self.transitions[start] = {}

                self.transitions[start][''] = self.transitions.get(start, {}).get('', []) + [child_start]

                if child_end not in self.transitions:
                    self.transitions[child_end] = {}

                self.transitions[child_end][''] = self.transitions.get(child_end, {}).get('', []) + [end]

            return start, end
        elif node.value == 'element':
            start = None
            end = None
            if node.children[0].token.type == 'LCBRA':
                start = self.new_state()
                end = self.new_state()
                child_start, child_end = self._build(node.children[1])
                if start not in self.transitions:
                    self.transitions[start] = {}

                if child_end not in self.transitions:
                    self.transitions[child_end] = {}

                self.transitions[start][''] = self.transitions.get((start, ''), []) + [child_start]
                self.transitions[start][''] += [end]
                self.transitions[child_end][''] = self.transitions.get((child_end, ''), []) + [child_start]
                self.transitions[child_end][''] += [end]

                return start, end
            elif node.children[0].token.type == 'LSBRA':
                start = self.new_state()
                end = self.new_state()
                child_start, child_end = self._build(node.children[1])
                if start not in self.transitions:
                    self.transitions[start] = {}

                if child_end not in self.transitions:
                    self.transitions[child_end] = {}

                self.transitions[start][''] = self.transitions.get((start, ''), []) + [child_start]
                self.transitions[start][''] += [end]
                self.transitions[child_end][''] = self.transitions.get((child_end, ''), []) + [end]
                return start, end
            else:
                return self._build(node.children[0])
        # elif node.value == 'element' or node.value == 'regular' or (node.token and node.token.type == 'LPAR'):
        else:
            return self._build(node.children[0])

    def create_nka_file(self, filename="nka.py"):
        nka_code = f"""
class NKA:
    def __init__(self):
        self.transitions = {self.transitions}
        self.accepting_states = {self.accept_states} 
        self.start_state = {self.start_state} 

    def epsilon_closure(self, states):
        closure = set(states)
        stack = list(states)

        while stack:
            state = stack.pop()
            if '' in self.transitions.get(state, {{}}):
                for next_state in self.transitions[state]['']:
                    if next_state not in closure:
                        closure.add(next_state)
                        stack.append(next_state)
        return closure

    def check_word(self, word):
        current_states = {{self.start_state}}
        
        current_states = self.epsilon_closure(current_states)

        for symbol in word:
            next_states = set()
            for state in current_states:
                if symbol in self.transitions.get(state, {{}}):
                    next_states.update(self.transitions[state][symbol])
            
            current_states = self.epsilon_closure(next_states)

            if not current_states:
                return f"Word '{{word}}' is NOT ACCEPTED!"

        if any(state in self.accepting_states for state in current_states):
            return f"Word '{{word}}' is ACCEPTED!"
        else:
            return f"Word '{{word}}' is NOT ACCEPTED!"

if __name__ == "__main__":
    nka = NKA()

    while True:
        word = input("Enter input word: ").strip()

        if word == "quit":
            break

        print(nka.check_word(word))
"""
        with open(filename, "w") as f:
            f.write(nka_code)
