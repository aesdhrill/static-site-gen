

class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list[HTMLNode] | None = None, props: dict[str, str]| None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self)-> str :
        if self.props is None:
            return ""
        ret = ""
        for k, v in self.props.items():
            ret += f"{k}=\"{v}\" "

        return ret[:-1]

    def __repr__(self):
        return f"HTMLNode({self.tag},{self.value},{self.children}, {self.props})"

    def __eq__(self, other:HTMLNode):
        return (
            self.tag == other.tag
            and self.value == other.value
            and self.children == other.children
            and self.props == other.props
        )


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None = None, value: str =  None, props = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError('LeafNode must have a value')
        
        if self.tag is None:
            return self.value

        if self.props:
            return f"<{self.tag} {self.props_to_html()}>{self.value}</{self.tag}>"

        return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag},{self.value}, {self.props})"
