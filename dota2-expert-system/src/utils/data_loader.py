def load_heroes(file_path):
    heroes = []
    with open(file_path, 'r') as file:
        for line in file:
            name, role, tags = line.strip().split(',')
            heroes.append(Hero(name=name, role=role, tags=tags.split(';')))
    return heroes

def load_tags(file_path):
    tags = []
    with open(file_path, 'r') as file:
        for line in file:
            tags.append(line.strip())
    return tags

def validate_hero_data(hero_data):
    required_fields = ['name', 'role', 'tags']
    for field in required_fields:
        if field not in hero_data:
            raise ValueError(f"Missing required field: {field}")

def preprocess_hero_data(raw_data):
    processed_data = []
    for hero in raw_data:
        validate_hero_data(hero)
        processed_data.append(hero)
    return processed_data