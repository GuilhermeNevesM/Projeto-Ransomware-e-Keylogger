from cryptography.fernet import Fernet
import ransomware.ransomware as ransomware

carregar_chave = ransomware.carregar_chave

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_desencriptados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_desencriptados)

encontrar_arquivos = ransomware.encontrar_arquivos

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test-files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Descriptografia executada! Arquivos recuperados!")
    

if __name__ == "__main__":
    main()