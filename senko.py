import urequests
import machine
import gc

class Senko:
    def __init__(self, user, repo, url=None, branch="main", working_dir="app", files=["main.py"], headers={}):
        self.base_url = "https://raw.githubusercontent.com/{}/{}/{}/".format(user, repo, branch) if not url else url
        self.headers = headers
        self.files = files
        self.working_dir = working_dir

    def _get_file(self, url):
        response = urequests.get(url, headers=self.headers)
        if response.status_code == 200:
            return response.text
        else:
            return None

    def _check_hash(self, x, y):
        # Semplificazione: controlla solo se il contenuto è diverso
        return x != y

    def update(self):
        print("Controllo aggiornamenti su GitHub...")
        updated = False
        for file in self.files:
            # Scarica la versione online
            latest_version = self._get_file(self.base_url + file)
            if not latest_version:
                print("Impossibile scaricare:", file)
                continue
            
            # Leggi la versione locale
            local_version = None
            try:
                with open(file, "r") as f:
                    local_version = f.read()
            except:
                pass

            # Se diverso, sovrascrivi
            if local_version != latest_version:
                print("Aggiornamento trovato per:", file)
                with open(file, "w") as f:
                    f.write(latest_version)
                updated = True
            else:
                print(file, "è aggiornato.")
        
        if updated:
            print("Aggiornamento completato. Riavvio in corso...")
            machine.reset()
            return True
        return False