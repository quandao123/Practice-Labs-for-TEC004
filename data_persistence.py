# import json,
import csv
import json
from lab_4 import market_dashboard


def export_to_json(listings, filename):
    luu_tru = [
        {**obj.__dict__, "type": type(obj).__name__} for obj in listings
    ]
# **obj.__dict__ (Unpack dict đó vào một dict mới)

# "type" : tpye(obj).__name__ (Thêm key "type" với giá trị là tên class, ví dụ "Villa", "Apartment")

# for obj in listings (Lặp qua từng object trong danh sách)

# obj.__dict__Lấy toàn bộ attributes của object dưới dạng dict, ví dụ {"name": "Villa A", "price": 500}

# {**..., "type": ...}Gộp lại thành một dict hoàn chỉnh

    with open(filename, "w", encoding="utf-8") as fh:
        json.dump(luu_tru, fh, indent=4)
# With ... as fh: (With de python tu dong dong file khi xong)

# fh (ghi vao file nao)

# open ( open)

# filename (ten file can tao)

# "w" (che do write_tao file moi, neo file co roi thi ghi de len)

# encoding="utf-8"Dùng bảng mã UTF-8 để hỗ trợ tiếng Việt, emoji, ký tự đặc biệt


if __name__ == "__main__":
    export_to_json(market_dashboard, "listings.json")


def import_from_json(filename):
    with open(filename, "r", encoding="utf-8") as fh:
        raw_list = json.load(fh)
    # open(filename) (Mở file JSON theo tên được truyền vào)
    # "r" (Chế độ read — chỉ đọc, không ghi)
    # json.load(fh) (Đọc nội dung file → trả về list of dicts)
    # raw_list (Biến lưu danh sách dict thô, chưa phải objects)

    from specialized_housing import Apartment, Villa, Penthouse
    class_map = {
        "Apartment": Apartment,
        "Villa":     Villa,
        "Penthouse": Penthouse,
    }
    # class_map (Dict dùng để tra tên class từ string → class thực sự)
    # "Apartment": Apartment (Key là string từ JSON, value là class Python)

    rehydrated = []
    for data in raw_list:
        property_type = data["type"]
        # data["type"] (Lấy tên class đã lưu trong JSON, ví dụ "Villa")

        cls = class_map[property_type]
        # class_map[property_type] (Tra ra class thực sự tương ứng)

        kwargs = {
            (k if k != "price_bil_vnd" else "price"): v
            for k, v in data.items()
            if k != "type"
        }
        # data.items() (Lặp qua từng cặp key-value trong dict)
        # if k != "type" (Bỏ key "type" ra vì constructor không nhận tham số này)
        # k if k != "price_bil_vnd" else "price" (Đổi tên key cho khớp constructor)
        # kwargs (Dict sạch, sẵn sàng unpack vào constructor)

        obj = cls(**kwargs)
        # cls(**kwargs) (Gọi constructor, unpack kwargs vào — tạo object thật)

        rehydrated.append(obj)
        # rehydrated (Danh sách objects đã được dựng lại)

    print("\n─── Rehydrated objects ───")
    for obj in rehydrated:
        print(f"  type={type(obj)}")
    # type(obj) (Chứng minh đây là Apartment/Villa/Penthouse thật, không phải dict)

    return rehydrated


if __name__ == "__main__":
    export_to_json(market_dashboard, "listings.json")
    import_from_json("listings.json")


def export_to_csv(listings, filename):
    header = ['id', 'address', 'price', 'sqm', 'type']
    # header (Danh sách tên cột — đúng thứ tự sẽ xuất hiện trong file CSV)
    # 'id' luôn là cột đầu tiên theo yêu cầu

    with open(filename, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        # csv.writer(fh) (Tạo writer object — dùng để ghi từng hàng vào file)
        # newline="" (Tránh Python tự thêm dòng trống thừa giữa các hàng trên Windows)

        writer.writerow(header)
        # writerow(header) (Ghi hàng đầu tiên — tên các cột)

        for obj in listings:
            writer.writerow([
                obj.prop_id,        # id — luôn là cột đầu tiên
                obj.address,        # address
                obj.price_bil_vnd,  # price
                obj.sqm,            # sqm
                type(obj).__name__  # type — lấy tên class thực sự
            ])
            # writer.writerow([...]) (Ghi 1 hàng dữ liệu cho mỗi object)

    print(f"Exported {len(listings)} listings → '{filename}'")


if __name__ == "__main__":
    export_to_json(market_dashboard, "listings.json")
    import_from_json("listings.json")
    export_to_csv(market_dashboard, "market_report.csv")


def add_property_from_input(listings):
    print("\n─── Add New Property ───")

    # Bước 1: Chọn loại property
    print("Type: 1) Apartment  2) Villa  3) Penthouse")
    while True:
        try:
            choice = int(input("Enter choice (1/2/3): "))
            if choice not in [1, 2, 3]:
                raise ValueError
            break
        except ValueError:
            print("Invalid choice. Please enter 1, 2, or 3.")

    # Bước 2: Nhập thông tin chung
    address = input("Enter address: ")

    while True:
        try:
            price = float(input("Enter price (Billion VND): "))
            # float() sẽ raise ValueError nếu user nhập chuỗi như "Ten"
            if price <= 0:
                raise ValueError
            break
        except ValueError:
            print("Invalid price. Please enter a positive number (e.g. 5.5).")

    while True:
        try:
            sqm = float(input("Enter area (sqm): "))
            if sqm <= 0:
                raise ValueError
            break
        except ValueError:
            print(" Invalid sqm. Please enter a positive number (e.g. 80).")

    # Bước 3: Nhập thông tin riêng theo loại
    from specialized_housing import Apartment, Villa, Penthouse

    # Bước 4: Tự động gán prop_id mới = max hiện tại + 1
    new_id = max(p.prop_id for p in listings) + 1
    # max(...) + 1 (Đảm bảo ID luôn unique, không trùng với bất kỳ ID nào đã có)

    if choice == 1:
        while True:
            try:
                floor_level = int(input("Enter floor level: "))
                if floor_level <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Invalid floor. Please enter a positive integer.")
        new_obj = Apartment(prop_id=new_id, address=address,
                            price=price, sqm=sqm, floor_level=floor_level)

    elif choice == 2:
        has_pool = input("Has pool? (yes/no): ").strip().lower() == "yes"
        new_obj = Villa(prop_id=new_id, address=address,
                        price=price, sqm=sqm, has_pool=has_pool)

    else:
        has_elevator = input(
            "Has private elevator? (yes/no): ").strip().lower() == "yes"
        new_obj = Penthouse(prop_id=new_id, address=address,
                            price=price, sqm=sqm, has_private_elevator=has_elevator)

    # Bước 5: Thêm vào danh sách
    listings.append(new_obj)
    print(f"\nProperty added successfully with ID: {new_id}")
    new_obj.display_listing()

    return listings


if __name__ == "__main__":
    export_to_json(market_dashboard, "listings.json")
    import_from_json("listings.json")
    export_to_csv(market_dashboard, "market_report.csv")
    add_property_from_input(market_dashboard)
