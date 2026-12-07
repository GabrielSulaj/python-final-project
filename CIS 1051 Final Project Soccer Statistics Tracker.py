# Soccer Stat Tracker - CS 1051 Final Project Gabriel Sulaj 2026
# Enter your own player stats. The program saves them automatically.

import json
from pathlib import Path

SAVE_FILE = Path(__file__).with_name('players.json')


def load_players():
    if SAVE_FILE.exists():
        try:
            with open(SAVE_FILE, 'r', encoding='utf-8') as file:
                data = json.load(file)
            if isinstance(data, dict):
                return data
        except (OSError, json.JSONDecodeError):
            print('Could not read saved data. Starting with an empty tracker.')
    return {}


def save_players():
    try:
        with open(SAVE_FILE, 'w', encoding='utf-8') as file:
            json.dump(players, file, indent=4)
    except OSError as error:
        print('Unable to save player statistics:', error)


def nonnegative_number(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print('Please enter a whole number of 0 or more.')


def add_player():
    name = input('Player name: ').strip()
    if not name:
        print('Player name cannot be blank.')
    elif name.lower() in (existing.lower() for existing in players):
        print('That player already exists.')
    else:
        team = input('Team: ').strip()
        goals = nonnegative_number('Goals: ')
        assists = nonnegative_number('Assists: ')
        games = nonnegative_number('Games played: ')
        players[name] = {'team': team, 'goals': goals, 'assists': assists, 'games': games}
        save_players()
        print('Player added and saved!')


def view_players():
    if not players:
        print('No players have been added yet.')
        return
    for name, stats in players.items():
        print('\n' + name + ' - ' + stats['team'])
        print('Goals:', stats['goals'])
        print('Assists:', stats['assists'])
        print('Games played:', stats['games'])
        print('Goal contributions:', stats['goals'] + stats['assists'])
        if stats['games'] > 0:
            print('Goals per game:', round(stats['goals'] / stats['games'], 2))


def update_stats():
    name = input('Player name to update: ').strip()
    match = next((existing for existing in players if existing.lower() == name.lower()), None)
    if match is None:
        print('Player not found.')
        return
    print('Enter NEW totals for', match)
    players[match]['goals'] = nonnegative_number('Total goals: ')
    players[match]['assists'] = nonnegative_number('Total assists: ')
    players[match]['games'] = nonnegative_number('Total games played: ')
    save_players()
    print('Statistics updated and saved!')


def top_scorers():
    if not players:
        print('No players have been added yet.')
        return
    print('\nTOP GOAL SCORERS')
    ranked = sorted(players.items(), key=lambda item: item[1]['goals'], reverse=True)
    for position, (name, stats) in enumerate(ranked, start=1):
        print(str(position) + '.', name + ':', stats['goals'], 'goals')


players = load_players()



def main():
    while True:
        print('\nSOCCER STAT TRACKER')
        print('1. Add player')
        print('2. View players')
        print('3. Update player stats')
        print('4. Top goal scorers')
        print('5. Exit')

        choice = input('Choose an option: ')

        if choice == '1':
            add_player()
        elif choice == '2':
            view_players()
        elif choice == '3':
            update_stats()
        elif choice == '4':
            top_scorers()
        elif choice == '5':
            print('Goodbye!')
            break
        else:
            print('Invalid option.')