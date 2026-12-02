"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    try: 
        k = int(input("Số người: "))
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    if k <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    result = top_fast(players, k)
    for rank , player in enumerate(result, start=1):
        print(f"{rank}. {player[0]} - {player[1]} điểm")
    # raise NotImplementedError


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ")
    delta = input("Điểm trận (+/-): ")
    try: 
        player = apply_match(players, name, delta)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return 
    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")
    
    # raise NotImplementedError


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    for n, old_ms, new_ms in rows:
        print(f"{n} | {old_ms:.2f} | {new_ms:.2f}")
    # raise NotImplementedError


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
        show_menu()
        try:
            choose = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        match choose:
            case 1:
                top_menu(players)
            case 2:
               match_menu(players)
            case 3:
                name = input("Tên người chơi: ")
                player = find_player(players, name)
                if player is None:
                    print(f"Không có người chơi {name.strip()}")
                    continue
                rank = rank_fast(players, name)
                print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")
            case 4:
                benchmark_menu()
            case 5:
                print("Đã khóa bảng xếp hạng. GG!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    # raise NotImplementedError


if __name__ == "__main__":
    players = make_players()
    main()
