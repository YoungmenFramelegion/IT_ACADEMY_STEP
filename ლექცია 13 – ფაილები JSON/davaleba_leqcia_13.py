import json
import os

chess_players = [
    {'id': 19, 'name': 'Jobava', 'country': 'Georgia', 'rating': 2588, 'age': 41},
    {'id': 28, 'name': 'Caruana', 'country': 'USA', 'rating': 2781, 'age': 32},
    {'id': 35, 'name': 'Giri', 'country': 'Netherlands', 'rating': 2771, 'age': 30},
    {'id': 84, 'name': 'Carlsen', 'country': 'Norway', 'rating': 2864, 'age': 34},
    {'id': 118, 'name': 'Ding', 'country': 'China', 'rating': 2799, 'age': 32},
    {'id': 139, 'name': 'Karjakin', 'country': 'Russia', 'rating': 2747, 'age': 35},
    {'id': 258, 'name': 'Duda', 'country': 'Poland', 'rating': 2731, 'age': 31},
    {'id': 301, 'name': 'Vachier-Lagrave', 'country': 'France', 'rating': 2737, 'age': 34},
    {'id': 403, 'name': 'Nakamura', 'country': 'USA', 'rating': 2768, 'age': 36},
]

new_players = [
    {'id': 568, 'name': 'Kasparov', 'country': 'Russia', 'rating': 2705, 'age': 56},
    {'id': 189, 'name': 'Karpov', 'country': 'Russia', 'rating': 2698, 'age': 59},
]

def get_absolute_path(filename):
    with open(filename, 'a') as file:
        return os.path.abspath(file.name)

def read_json_content(filename):
    with open(filename, 'r') as file:
        return json.load(file)

def append_to_content(existing_data, new_data):
    existing_data.extend(new_data)
    return existing_data

def update_json_file(filename, updated_data):
    with open(filename, 'w') as file:
        json.dump(updated_data, file, indent=4)

filename = "players.json"

update_json_file(filename, chess_players)

file_path = get_absolute_path(filename)
print(file_path)

current_content = read_json_content(filename)

updated_content = append_to_content(current_content, new_players)

update_json_file(filename, updated_content)