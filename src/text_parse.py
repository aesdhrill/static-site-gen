import re
from textnode import TextNode, TextType
#from htmlnode import LeafNode, ParentNode

def extract_markdown_images(text)-> list[tuple[str,str]]:
    # text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    if '!' not in text:
        return []

    urls = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    # my version
    # urls = re.findall(r"\!\[(.*?)\]\((.*?)\)", text)
    
    return urls



def extract_markdown_links(text)-> list[tuple[str,str]]:
    # my version
    # urls = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    urls = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    
    return urls


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType)-> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            # handle nodes without specified delimiter (keep unchanged)
            if delimiter not in node.text:
                new_nodes.append(node)
                continue

            if node.text.count(delimiter) % 2 != 0:
                raise Exception(f"Unclosed delimiter: '{delimiter}'")

                
            parsed_text = node.text.split(delimiter, maxsplit=2)
            while len(parsed_text) > 2:
                if parsed_text[0] != '':
                    new_nodes.append(TextNode(parsed_text[0], TextType.TEXT))
                new_nodes.append(TextNode(parsed_text[1], text_type))
                parsed_text = parsed_text[2].split(delimiter, maxsplit=2)
            if len(parsed_text) == 1 and parsed_text[0] != '':
                new_nodes.append(TextNode(parsed_text[0], TextType.TEXT))

           
            
            parsed_text = node.text.split(delimiter)
            text_len = len(parsed_text)

    return new_nodes


