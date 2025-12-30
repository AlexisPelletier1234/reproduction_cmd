import os


def dir(repertoire):
    for fichier in os.listdir(repertoire):
        print(fichier)

def cd(repertoire):
    os.chdir(repertoire)
    dir(".")

def mkdir(repertoire):
    os.mkdir(repertoire)

def rmdir(repertoire):
    os.rmdir(repertoire)

def rm(fichier):
    os.remove(fichier)

def mkfile(fichier, content):
    with open(fichier, "w", encoding="utf-8") as f:
        f.write(content)

def ren(old_name, new_name):
    os.rename(old_name, new_name)

def help():
    print("dir - dir *repertoire* -  Afficher un répertoire (répertoire courant par défaut)")
    print("cd - cd *repertoire* - Changer le répertoire courant")
    print("mkdir - mkdir *repertoire* - Créer un nouveau répertoire")
    print("rmdir - rmdir *repertoire* - Supprimer un répertoire")
    print("rm - rm *fichier* - Supprimer un fichier")
    print("mkfile - mkfile *fichier* - Créer un fichier")
    print("ren - ren *oldname* *newname* - Modifier le nom d'un fichier")
    print("help - help - Demander de l'aide")



def main():
    while (0!=1):
        try :
            command = input("Entrez une commande : ")

            if " " in command :
                parts = command.split()
                command = parts[0]
                option = parts[1]
            else :
                option = "."


            if command == "dir":
                dir(option)



            if command == "cd":
                cd(option)


            if command == "mkdir":
                mkdir(option)

            if command == "rmdir":
                rmdir(option)

            if command == "rm":
                rm(option)

            if command == "mkfile":
                content =  input("Que voulez vous écrire : \n")
                mkfile(option, content)
            
            if command == "ren":
                content = input("Nouveau nom : ")
                ren(option, content)

            if command == "help":
                help()
        except Exception as e :
            print("Erreur de syntaxe dans la commande - " + command)
        finally:
            print("")
main()

