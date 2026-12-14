from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.modal import CModal
from carbonkivy.uix.screen import CScreen


class ProfileEditorModal(CModal):
    pass


KV = """
<ProfileEditorModal>:
    CModalLayout:
        CModalHeader:
            CModalHeaderLabel:
                text: "Account"
            CModalHeaderTitle:
                text: "Edit Profile"

        CModalBody:
            CTabLayout:
                size_hint: 1, None
                height: dp(260)

                CTabHeader:
                    tab_manager: profile_tabs

                    CTabHeaderItem:
                        primary_text: "Personal"
                        icon: "user"
                        name_tab: "personal"
                        selected: True

                    CTabHeaderItem:
                        primary_text: "Security"
                        icon: "locked"
                        name_tab: "security"

                CTabManager:
                    id: profile_tabs
                    size_hint: 1, 1

                    CTab:
                        name: "personal"
                        CBoxLayout:
                            orientation: "vertical"
                            padding: [0, dp(24), 0, 0]
                            spacing: dp(32)
                            CTextInputLayoutCircular:
                                CTextInputLabel:
                                    text: "Full Name"
                                CTextInput:
                                    hint_text: "Jane Doe"

                    CTab:
                        name: "security"
                        CBoxLayout:
                            orientation: "vertical"
                            padding: [0, dp(24), 0, 0]
                            spacing: dp(32)
                            CTextInputLayoutCircular:
                                CTextInputLabel:
                                    text: "New Password"
                                CTextInput:
                                    password: True
                                    hint_text: "••••••••"

        CModalFooter:
            CGridLayout:
                cols: 2
                adaptive: [False, True]
                spacing: dp(1)

                CButtonSecondary:
                    text: "Cancel"
                    role: "Extra Large"
                    size_hint_x: 1
                    on_press: root.dismiss()

                CButtonPrimary:
                    text: "Save"
                    role: "Extra Large"
                    size_hint_x: 1
                    on_press: root.dismiss()

    CModalCloseButton:

CScreen:
    CButtonPrimary:
        text: "Edit Profile"
        icon: "user--profile"
        role: "Large Productive"
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        on_press: app.modal.open()
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        self.modal = ProfileEditorModal()
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
