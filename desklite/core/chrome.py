import os
import subprocess as sps

def run(app, url: str) -> None:
    path = _find_chrome_win()    
    return sps.Popen([path, '--app=%s' % url],
                    stdout=sps.PIPE, stderr=sps.PIPE, stdin=sps.PIPE)



def _find_chrome_win() -> str | None:
    import winreg as reg
    reg_path = r'SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe'
    chrome_path: str | None= None

    for install_type in reg.HKEY_CURRENT_USER, reg.HKEY_LOCAL_MACHINE:
        try:
            reg_key = reg.OpenKey(install_type, reg_path, 0, reg.KEY_READ)
            chrome_path = reg.QueryValue(reg_key, None)
            reg_key.Close()
            if not os.path.isfile(chrome_path):
                continue
        except WindowsError:
            chrome_path = None
        else:
            break

    return chrome_path