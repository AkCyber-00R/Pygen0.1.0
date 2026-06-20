import os
import argparse




class Generator:
    def __init__(self,Pname,location):
        self.locaation=location
        self.project=Pname
        
    
    def dircreation(self):
        try:
            project = self.__creation_project()
            if project == True :
                chemin=os.path.join(self.locaation,self.project)
                os.chdir(chemin)
                subdirs = ["App/core", "App/models", "App/controllers", "App/services", "App/views", "App/utils"]
                for sub in subdirs:
                    os.makedirs(sub, exist_ok=True)
                    
                autre_docier=["tests","docs","assets","data"] 
                for dir in autre_docier:
                    os.makedirs(dir,exist_ok=True)  
                    
                    
                
                indique="Liste des dépendances et bibliothèques nécessaires à l'exécution du projet."
                self.__filecreation("requirements","txt",indique)
                self.__filecreation("README","md","Remplicer le guide d'utilisation ici")
                self.__filecreation("","gitignore","")
                self.__filecreation("main","py")
                
                     
        except Exception as e:
            print(e)
                
        
    
    
    def __filecreation(self,filename,extention,contenue=None):
        try:
            with open(file = f"{filename}.{extention}",mode="w",encoding="utf-8") as file:
                file.write(contenue)
                return True
        except Exception as e:
            return e
                
          
        
    def __creation_project(self):
        try:
            os.chdir(rf"{self.locaation}")
            if os.path.exists(self.project):
                return "Ce project existe deja"
            else:
                os.makedirs(self.project)
                return True
        except Exception as e:
            return e
        


def main():
    parser = argparse.ArgumentParser(prog="Pygen")

    parser.add_argument("--version", action="store_true")

    subparsers = parser.add_subparsers(dest="command")

    create = subparsers.add_parser("create")
    create.add_argument("project_name")
    create.add_argument("--path", default=os.getcwd())

    args = parser.parse_args()

    if args.version:
        print("Pygen version 0.1.0")
        return

    if args.command == "create":
        Generator(args.project_name, args.path).dircreation()


if __name__ == "__main__":
    main()
    
    
    
       
#g=Generator("Test",os.getcwd())
#g.dircreation()