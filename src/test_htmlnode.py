import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node1 = HTMLNode('a','Click here', props={'href': 'https://google.com', 'target': '_blank'})
        node2 = HTMLNode('p' 'Click here')
        self.assertNotEqual(node1, node2)

        node3 = HTMLNode('a','Click here', props={'href': 'https://google.com', 'target': '_blank'})
        self.assertEqual(node1, node3)

        node4 = HTMLNode('p', 'Click here', props={'style': 'font-weight: bold;'})
        self.assertNotEqual(node1, node4)

        node5 = HTMLNode('div', children=[HTMLNode('p', 'test-stuff')])
        node6 = HTMLNode('div', children=[HTMLNode('p', 'test-stuff')])

        self.assertEqual(node5, node6)

    def test_htmlnode_props_to_html(self):
        node1 = HTMLNode('a','Click here', props={'href': 'https://google.com', 'target': '_blank'})
        node2 = HTMLNode('p' 'Click here')

        self.assertEqual(node1.props_to_html(), ' href="https://google.com" target="_blank"')
        self.assertEqual(node2.props_to_html(), '')


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node1 = LeafNode('p', 'Paragraph of text', {'style': 'font-weight: bold;'})
        self.assertEqual(node1.to_html(), '<p style="font-weight: bold;">Paragraph of text</p>')
        

        node2 = LeafNode('p', None)
        with self.assertRaises(ValueError):
            node2.to_html()

        node3 = LeafNode(None, 'Test raw string')
        self.assertEqual(node3.to_html(), 'Test raw string')

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_deep_nested(self):
        grand_grandchild_node = LeafNode('b', 'grand_grandchild')
        grandchild_node = ParentNode("p", [grand_grandchild_node])
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><p><b>grand_grandchild</b></p></span></div>",
        )


    def test_to_html_value_error(self):
        node1 = LeafNode('span', 'child')
        node2 = ParentNode(None, [node1])
        with self.assertRaises(ValueError):
            node2.to_html()


    def test_to_html_no_children_error(self):
        node2 = ParentNode('div', None)
        with self.assertRaises(ValueError):
            node2.to_html()

    def test_to_html_empty_children(self):
        node = ParentNode('div', [])
        self.assertEqual(
            node.to_html(),
            '<div></div>'
        )

    def test_to_html_parent_props(self):
        child1 = LeafNode('span', 'child')
        node = ParentNode('div', [child1], {'id': 'szyfr123'})
        self.assertEqual(
                node.to_html(),
                '<div id="szyfr123"><span>child</span></div>'
        )

    def test_to_html_mixed_children(self):
        child1 = LeafNode('span', 'child')
        child2 = ParentNode('div', [LeafNode('span', 'spam', {'style': 'color: blue;'})])
        child3 = LeafNode(None, 'raw text')
        node = ParentNode('div', [child1, child2, child3])

        self.assertEqual(
                node.to_html(),
                '<div><span>child</span><div><span style="color: blue;">spam</span></div>raw text</div>'
        )



if __name__ == '__main__':
    unittest.main()
