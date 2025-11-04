# Внесенные изменения в функции load_level
def load_level(file_path):
    with open(file_path, 'r') as file:
        level = [line.strip() for line in file]
    return level
