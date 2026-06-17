from operator import itemgetter


def get_status(hp):
    if hp <= 0:
        return "Đã gục ngã"

    if hp < 50:
        return "Nguy hiểm"

    if hp < 100:
        return "Ổn định"

    return "Sung sức"


def display_players(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")

    index = 0

    while index < len(records):
        player = records[index]

        print(
            f"{index + 1}. "
            f"Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {get_status(player['hp'])}"
        )

        index += 1

    print("------------------------------")


def show_leaderboard(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    leaderboard = sorted(
        records,
        key=itemgetter("level", "gold", "hp"),
        reverse=True
    )

    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")

    index = 0

    while index < len(leaderboard):
        player = leaderboard[index]

        print(
            f"{index + 1}. "
            f"{player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )

        index += 1

    print("--------------------------------")