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

            # Identificăm arborii existenți
            for email in account[1:]:
                if email in mail_account:
                    exist.add(mail_account[email])

            if exist:
                # Alegem arborele cel mai mare
                root = max(exist, key=lambda node: len(node.children))

                # Unim arborii mai mici cu cel mai mare
                for node in exist:
                    if node == root:
                        continue

                    for email in node.children:
                        root.children.add(email)
                        mail_account[email] = root

                    nodes.remove(node)

            else:
                root = Node(name)
                nodes.add(root)

            # Adăugăm emailurile contului curent
            for email in account[1:]:
                root.children.add(email)
                mail_account[email] = root

        # Construim rezultatul
        result = []

        for node in nodes:
            result.append([node.name] + sorted(node.children))

        return result