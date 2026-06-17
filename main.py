
'''
1. Phân tích module/package
-->
- main.py: Chứa menu điều hướng chính và hàm main().
- data/players.py: Chứa dữ liệu người chơi ban đầu.
- utils/player_utils.py: Chứa hàm tìm kiếm và chuẩn hóa mã người chơi.
- utils/item_utils.py: Chứa chức năng mở rương và mua vật phẩm.
- utils/battle_utils.py: Chứa chức năng chiến đấu với quái vật.
- reports/dungeon_report.py: Chứa chức năng hiển thị danh sách người chơi và bảng xếp hạng.

2. Phân tích Input/Output
-->
- find_player(records, player_id)
    Input: danh sách người chơi, mã người chơi.
    Output: vị trí người chơi trong danh sách hoặc -1.

- display_players(records)
    Input: danh sách người chơi.
    Output: hiển thị danh sách người chơi và trạng thái HP.

- open_treasure_chest(records)
    Input: danh sách người chơi.
    Output: cập nhật inventory hoặc gold sau khi mở rương.

- buy_item(records)
    Input: danh sách người chơi.
    Output: cập nhật gold và inventory sau khi mua vật phẩm.

- fight_monster(records)
    Input: danh sách người chơi.
    Output: cập nhật HP và gold sau trận chiến.

- export_player_report(records) / show_leaderboard(records)
    Input: danh sách người chơi.
    Output: hiển thị bảng xếp hạng.

- main()
    Input: lựa chọn từ menu.
    Output: điều hướng chương trình.

3. Modular Design
-->
Xây dựng hàm find_player(records, player_id) dùng chung cho các chức năng:
- Mở rương.
- Mua vật phẩm.
- Chiến đấu.

Lợi ích:
- Tránh lặp code.
- Dễ bảo trì.
- Dễ nâng cấp.
- Tái sử dụng logic tìm kiếm người chơi.

4. Thiết kế thuật toán
-->
Chức năng mua vật phẩm:
- Nhập mã người chơi.
- Tìm người chơi.
- Nhập tên vật phẩm.
- Kiểm tra vật phẩm có tồn tại.
- Kiểm tra đủ vàng.
- Trừ vàng.
- Thêm vật phẩm vào inventory.
- Thông báo kết quả.

Chức năng chiến đấu:
- Nhập mã người chơi.
- Tìm người chơi.
- Kiểm tra HP.
- Random quái vật.
- Trừ HP theo damage.
- Nếu HP > 0 thì cộng vàng thưởng.
- Nếu HP <= 0 thì thua trận.
- Hiển thị kết quả chiến đấu.
'''
from colorama import init
from data.players import player_records
from reports.dungeon_report import (
    display_players,
    show_leaderboard
)
from utils.item_utils import (
    open_treasure_chest,
    buy_item
)
from utils.battle_utils import fight_monster

import utils.player_utils as pu

init(autoreset=True)


def show_menu():
    print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
    print("1. Hiển thị danh sách người chơi")
    print("2. Mở rương báu ngẫu nhiên")
    print("3. Mua vật phẩm trong cửa hàng")
    print("4. Chiến đấu với quái vật")
    print("5. Xem bảng xếp hạng người chơi")
    print("6. Thoát chương trình")
    print("====================================================")


def main():
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                display_players(player_records)

            case "2":
                open_treasure_chest(player_records)

            case "3":
                buy_item(player_records)

            case "4":
                fight_monster(player_records)

            case "5":
                show_leaderboard(player_records)

            case "6":
                print("Cảm ơn bạn đã tham gia Rikkei Dungeon!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()