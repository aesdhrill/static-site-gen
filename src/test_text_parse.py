import unittest
from textnode import TextType, TextNode
from text_parse import split_nodes_delimiter, extract_markdown_images, extract_markdown_links


class TestMdInlineParse(unittest.TestCase):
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


class TestMdImageLinkParse(unittest.TestCase):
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


    def test_extract_single_image(self):
        text = "This is an image ![rick roll](https://i.imgur.com/aKaOqIh.gif)"

        self.assertEqual(
            extract_markdown_images(text),
            [("rick roll", "https://i.imgur.com/aKaOqIh.gif")]
        )

    def test_extract_multiple_images(self):
        text = (
            "![one](https://example.com/1.png) "
            "and "
            "![two](https://example.com/2.png)"
        )

        self.assertEqual(
            extract_markdown_images(text),
            [
                ("one", "https://example.com/1.png"),
                ("two", "https://example.com/2.png"),
            ]
        )

    def test_extract_no_images(self):
        text = "There are no images here"

        self.assertEqual(
            extract_markdown_images(text),
            []
        )

    def test_extract_images_ignores_links(self):
        text = (
            "![cat](cat.jpg) "
            "[google](https://google.com)"
        )

        self.assertEqual(
            extract_markdown_images(text),
            [
                ("cat", "cat.jpg")
            ]
        )

    def test_extract_single_link(self):
        text = "Visit [Google](https://google.com)"

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("Google", "https://google.com")
            ]
        )


    def test_extract_multiple_links(self):
        text = (
            "[Google](https://google.com) "
            "and "
            "[GitHub](https://github.com)"
        )

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("Google", "https://google.com"),
                ("GitHub", "https://github.com"),
            ]
        )

    def test_extract_no_links(self):
        text = "plain text"

        self.assertEqual(
            extract_markdown_links(text),
            []
        )

    def test_extract_links_ignores_images(self):
        text = (
            "![cat](cat.jpg) "
            "[Google](https://google.com)"
        )

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("Google", "https://google.com")
            ]
        )

    def test_adjacent_links(self):
        text = (
            "[one](https://one.com)"
            "[two](https://two.com)"
        )

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("one", "https://one.com"),
                ("two", "https://two.com"),
            ]
        )

    def test_mixed_markdown(self):
        text = (
            "Text "
            "![img1](a.png) "
            "[google](https://google.com) "
            "![img2](b.png)"
        )

        self.assertEqual(
            extract_markdown_images(text),
            [
                ("img1", "a.png"),
                ("img2", "b.png"),
            ]
        )

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("google", "https://google.com"),
            ]
        )

    def test_mixed_markdown(self):
        text = (
            "Text "
            "![img1](a.png) "
            "[google](https://google.com) "
            "![img2](b.png)"
        )

        self.assertEqual(
            extract_markdown_images(text),
            [
                ("img1", "a.png"),
                ("img2", "b.png"),
            ]
        )

        self.assertEqual(
            extract_markdown_links(text),
            [
                ("google", "https://google.com"),
            ]
        )
