class Node:
    def __init__(self, name):
        self.name = name
        self.children = set()


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        nodes = set()
        mail_account = {}

        for account in accounts:
            exist = set()
            name = account[0]
            root = Node(name)
            current_map = {}

            for i in range(1, len(account)):
                email = account[i]
                current_map[email] = root

                if email in mail_account:
                    exist.add(mail_account[email])

            if exist:
                root = max(exist, key=lambda node: len(node.children))

                for node in exist:
                    if node == root:
                        continue

                    for email in node.children:
                        root.children.add(email)
                        mail_account[email] = root

                    nodes.remove(node)
            else:
                nodes.add(root)

            for key in current_map:
                root.children.add(key)
                mail_account[key] = root

        result = []

        for node in nodes:
            current = [node.name]
            result.append(current + sorted(node.children))

        return result