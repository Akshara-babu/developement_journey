
class language:

    def __init__(self,lan_name):

        self.lan_name=lan_name

    def display(self):

        print(self.lan_name)


class Framewrk(language):

    def __init__(self,fr_name,lan_name):

        super().__init__(lan_name)

        self.fr_name=fr_name

    def display(self):

        super().display()
        
        print(self.fr_name)

Framewrk_instance=Framewrk("python","django")

Framewrk_instance.display()


Framewrk_instance1=Framewrk("python","flask")

Framewrk_instance1.display()
        