# tree.py

class Tree:
    def __init__(self, node):
        """
        Initialize the tree with a root node.
        Node is a dictionary with keys:
        - 'tag_name'
        - 'id'
        - 'text_content' (optional)
        - 'children' (list of child nodes)
        """
        self.node = node

    def get_element_by_id(self, target_id):
        """Return the first node dictionary with the given id, or None if not found."""
        return self._search_by_id(self.node, target_id)

    def _search_by_id(self, node, target_id):
        if node.get('id') == target_id:
            return node
        for child in node.get('children', []):
            result = self._search_by_id(child, target_id)
            if result:
                return result
        return None
