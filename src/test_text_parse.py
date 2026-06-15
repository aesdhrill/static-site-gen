import unittest
from textnode import TextType, TextNode
from text_parse import split_nodes_delimiter


class TestTextParse(unittest.TestCase):
    def test_code_split_basic(self):
        node = TextNode("This is `code` here", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" here", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_multiple_delimiters(self):
        node = TextNode("`a` and `b`", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        expected = [
            TextNode("a", TextType.CODE),
            TextNode(" and ", TextType.TEXT),
            TextNode("b", TextType.CODE),
        ]

        self.assertEqual(result, expected)

    def test_no_delimiters(self):
        node = TextNode("just plain text", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [node])


    def test_non_text_nodes_unchanged(self):
        node = TextNode("**bold** ignored", TextType.BOLD)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [node])


    def test_mixed_nodes(self):
        nodes = [
            TextNode("start `code` end", TextType.TEXT),
            TextNode("already bold", TextType.BOLD),
        ]

        result = split_nodes_delimiter(nodes, "`", TextType.CODE)

        expected = [
            TextNode("start ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" end", TextType.TEXT),
            TextNode("already bold", TextType.BOLD),
        ]

        self.assertEqual(result, expected)

    def test_unmatched_delimiter(self):
        node = TextNode("This is `broken text", TextType.TEXT)

        with self.assertRaises(Exception):  # or ValueError if you change it
            split_nodes_delimiter([node], "`", TextType.CODE)


    def test_multiple_pairs(self):
        node = TextNode("a `b` c `d` e", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        expected = [
            TextNode("a ", TextType.TEXT),
            TextNode("b", TextType.CODE),
            TextNode(" c ", TextType.TEXT),
            TextNode("d", TextType.CODE),
            TextNode(" e", TextType.TEXT),
        ]

        self.assertEqual(result, expected)


    def test_empty_code_section(self):
        node = TextNode("``", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        expected = [
            TextNode("", TextType.CODE),
        ]

        self.assertEqual(result, expected)
