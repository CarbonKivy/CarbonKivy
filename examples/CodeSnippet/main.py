from kivy.lang import Builder
from pygments import lexers  # noqa: F401

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

appkv = """
#:import JsonLexer pygments.lexers.JsonLexer

CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        padding: dp(24)
        spacing: dp(24)
        pos_hint: {"center_y": 0.5}

        CodeSnippetLayout:
            CodeSnippet:
                text:
                    "def greet(name: str) -> str:\\n" \\
                    "    return f'Hello, {name}!'"
                readonly: True
            CodeSnippetCopyButton:

        CodeSnippetLayout:
            CodeSnippet:
                lexer: JsonLexer()
                style_name: "colorful"
                text: '{"library": "carbonkivy", "version": "0.0.6"}'
                readonly: True
            CodeSnippetCopyButton:
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(appkv)


if __name__ == "__main__":
    MyApp().run()
