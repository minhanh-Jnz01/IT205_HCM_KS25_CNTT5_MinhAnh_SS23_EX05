def find_player(records, player_id):
    player_id = player_id.strip().upper()

    index = 0

    while index < len(records):
        if records[index]["player_id"] == player_id:
            return index
        index += 1

    return -1