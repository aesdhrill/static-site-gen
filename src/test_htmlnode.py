import unittest
from htmlnode import HTMLNode, LeafNode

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

        self.assertEqual(node1.props_to_html(), 'href="https://google.com" target="_blank"')
        self.assertEqual(node2.props_to_html(), '')


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node1 = LeafNode('p', 'Paragraph of text', {'style': 'font-weight: bold;'})
        self.assertEqual(node1.to_html(), '<p style="font-weight: bold;">Paragraph of text</p>')
        
        node2 = LeafNode('p', None)
        self.assertRaises(ValueError, node2.to_html)

        node3 = LeafNode(None, 'Test raw string')
        self.assertEqual(node3.to_html(), 'Test raw string')

        node4 = LeafNode(value="Test value")
        self.assertEqual(node4.to_html(), 'Test value')

if __name__ == '__main__':
    unittest.main()
