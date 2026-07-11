class ASTNode:
    def __init__(self, value, token=None):
        self.value = value
        self.token = token
        self.children = []

    def add(self, obj):
        if obj is not None:
            self.children.append(obj)


    def print_tree(self, prefix="", is_last=True):
        if self.value is None:
            return
        connector = "└── " if is_last else "├── "
        print(prefix + connector + (f"{self.token}" if self.token else self.value))

        prefix += "    " if is_last else "│   "
        child_count = len(self.children)
        for i, child in enumerate(self.children):
            child.print_tree(prefix, i == child_count - 1)


