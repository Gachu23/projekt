def open_file(path: str) -> str:
    if not path.endswith(".txt"):
        raise ValueError("zly format pliku")
    
    with open(path, 'r+', encoding="utf-8") as f:
        return f.read()        
    
def save_file(path: str, to_save: str) -> None:
    with open(path, 'w', encoding="utf-8") as f:
        f.write(to_save)