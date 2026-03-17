from abc import ABC,abstractmethod

class Editor:
    @abstractmethod
    def open(self): pass
    @abstractmethod
    def execute(self): pass
    @abstractmethod
    def debug(self):pass

class Vscode(Editor):
    def open(self):
        print("Vscode open")
    def execute(self):
        print("Vscode executed")
    def debug(self):
        print("Vscode debug")

Vscode_instance=Vscode()
Vscode_instance.open()
Vscode_instance.execute()
Vscode_instance.debug()