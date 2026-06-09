# Import class Property từ file housing_models.py để kế thừa
from housing_models import Property


# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — Apartment (Căn hộ với diện tích thực tế có bonus)
# ══════════════════════════════════════════════════════════════════════════════

# Tạo class Apartment kế thừa từ Property — Apartment "là một" Property
class Apartment(Property):

    # Constructor: nhận 5 tham số khi tạo object Apartment
    def __init__(self, prop_id, address, price, sqm, floor_level):
        # Gọi constructor của class cha (Property) để xử lý 4 thuộc tính chung
        super().__init__(prop_id, address, price, sqm)
        # Lưu thêm thuộc tính riêng của Apartment: tầng
        self.floor_level = floor_level

    # Phương thức tính diện tích thực tế (có thêm 5% diện tích ban công chung)
    def get_actual_area(self):
        # Nhân sqm với 1.05 = tăng 5%
        return self.sqm * 1.05

    # Ghi đè display_listing để in thông tin theo định dạng riêng của Apartment
    def display_listing(self):
        # Tính diện tích thực trước
        bonus_area = self.get_actual_area()
        # In ra thông tin căn hộ với tag [APT]
        print(f"[APT] ID: {self.prop_id} | Floor {self.floor_level} | "
              f"{self.address} | {self.price_bil_vnd}B VND | Area: {bonus_area:.2f} sqm")


# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — Villa (Biệt thự với phí bảo trì hàng tháng)
# ══════════════════════════════════════════════════════════════════════════════

# Tạo class Villa kế thừa từ Property
class Villa(Property):

    # Constructor: nhận thêm has_pool (True/False) so với Property
    def __init__(self, prop_id, address, price, sqm, has_pool):
        # Gọi constructor cha để xử lý các thuộc tính chung
        super().__init__(prop_id, address, price, sqm)
        # Lưu trạng thái có hồ bơi hay không
        self.has_pool = has_pool

    # Tính phí bảo trì hàng tháng = 0.05% giá bất động sản
    def calculate_maintenance(self):
        # 0.05% = chia cho 10000 hoặc nhân 0.0005
        return self.price_bil_vnd * 0.0005

    # Ghi đè display_listing theo định dạng riêng của Villa
    def display_listing(self):
        # Tính phí bảo trì
        fee = self.calculate_maintenance()
        # Chuyển True/False thành "Yes"/"No" cho dễ đọc
        pool_status = "Yes" if self.has_pool else "No"
        # In thông tin biệt thự với tag [VILLA]
        print(f"[VILLA] ID: {self.prop_id} | {self.address} | "
              f"{self.price_bil_vnd}B VND | Pool: {pool_status} | "
              f"Maintenance: {fee:.4f}B VND/month")

    # Phương thức cải tạo: thêm hồ bơi vào biệt thự chưa có
    def add_pool(self):
        # Thay đổi trạng thái has_pool thành True
        self.has_pool = True
        # Xác nhận thay đổi thành công
        print(f"--- System: Pool added to Villa ID [{self.prop_id}] ---")


# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — Penthouse (Căn hộ hạng sang với thuế xa xỉ 10%)
# ══════════════════════════════════════════════════════════════════════════════

# Tạo class Penthouse kế thừa từ Property
class Penthouse(Property):

    # Constructor: nhận thêm has_private_elevator (True/False)
    def __init__(self, prop_id, address, price, sqm, has_private_elevator):
        # Gọi constructor cha
        super().__init__(prop_id, address, price, sqm)
        # Lưu trạng thái có thang máy riêng hay không
        self.has_private_elevator = has_private_elevator

    # Tính giá sau thuế xa xỉ 10%
    def get_taxed_price(self):
        # Nhân 1.10 = tăng thêm 10%
        return self.price_bil_vnd * 1.10

    # Ghi đè display_listing theo định dạng riêng của Penthouse
    def display_listing(self):
        # Tính giá đã có thuế
        taxed = self.get_taxed_price()
        # Chuyển True/False thành "Yes"/"No"
        elevator_status = "Yes" if self.has_private_elevator else "No"
        # In thông tin penthouse với tag [PENTHOUSE]
        print(f"[PENTHOUSE] ID: {self.prop_id} | Private Elevator: {elevator_status} | "
              f"{self.address} | Total (incl. 10% tax): {taxed:.2f}B VND")


# ══════════════════════════════════════════════════════════════════════════════
# STEP 1-3: Tạo và kiểm tra từng loại bất động sản
# ══════════════════════════════════════════════════════════════════════════════

print("\n=== STEP 1: Apartment ===")
# Tạo object Apartment với Mock Data C
apt_a = Apartment(201, "Ocean Park, Gia Lam", 3.1, 55, 15)
# Gọi display_listing của Apartment (không phải của Property)
apt_a.display_listing()

print("\n=== STEP 2: Villa ===")
# Tạo object Villa với Mock Data D — has_pool=True
villa_a = Villa(301, "Vinhomes Riverside", 35.0, 300, True)
# Gọi display_listing của Villa
villa_a.display_listing()

print("\n=== STEP 3: Penthouse ===")
# Tạo object Penthouse với Mock Data E — has_private_elevator=True
pent_a = Penthouse(401, "Keangnam Landmark 72", 15.5, 250, True)
# Gọi display_listing của Penthouse
pent_a.display_listing()


# ══════════════════════════════════════════════════════════════════════════════
# STEP 4 — Market Dashboard (Đa hình — Polymorphism)
# ══════════════════════════════════════════════════════════════════════════════

# Tạo danh sách chứa 6 bất động sản: 2 Apartment, 2 Villa, 2 Penthouse
market_dashboard = [
    Apartment(201, "Ocean Park, Gia Lam",   3.1,  55,  15),
    Apartment(202, "Vinhomes Smart City",   4.8,  70,  22),
    Villa(301, "Vinhomes Riverside",   35.0, 300, True),
    Villa(302, "An Khang Villa",       18.5, 200, False),  # chưa có hồ bơi
    Penthouse(401, "Keangnam Landmark 72", 15.5, 250, True),
    Penthouse(402, "Landmark 81",          22.0, 180, False),
]

# Hàm tạo báo cáo thị trường — nhận vào danh sách bất động sản


def generate_market_report(listings):
    for prop in listings:
        prop.display_listing()
    total = sum(prop.price_bil_vnd for prop in listings)
    print(f"Total Market Value: {total:.1f}B VND")


# Gọi hàm với danh sách market_dashboard
generate_market_report(market_dashboard)


# ══════════════════════════════════════════════════════════════════════════════
# STEP 5 — Tìm kiếm theo loại (isinstance)
# ══════════════════════════════════════════════════════════════════════════════

# Hàm kiểm tra hồ bơi — chỉ áp dụng cho Villa
def villa_inspection(listings):
    print("\n=== STEP 5: Pool Inspection Log ===")
    # Lặp qua tất cả bất động sản
    for prop in listings:
        # isinstance() trả về True nếu prop là object thuộc class Villa
        if isinstance(prop, Villa):
            # Chỉ Villa mới cần kiểm tra hồ bơi
            print(
                f"--- Inspection Required for Pool at Property [{prop.prop_id}] ---")
        else:
            # Apartment và Penthouse không cần kiểm tra
            print(
                f"--- Property [{prop.prop_id}] does not require pool inspection ---")


# Gọi hàm với danh sách market_dashboard
villa_inspection(market_dashboard)


# ══════════════════════════════════════════════════════════════════════════════
# STEP 6 — Thay đổi trạng thái động (Cải tạo thêm hồ bơi)
# ══════════════════════════════════════════════════════════════════════════════

# Lấy Villa ID 302 (An Khang Villa) — index 3 trong danh sách — đang không có hồ bơi
villa_no_pool = market_dashboard[3]

print("\n=== STEP 6: Pool Renovation ===")
# In trạng thái TRƯỚC khi cải tạo
print("BEFORE:")
villa_no_pool.display_listing()

# Gọi add_pool() để thay đổi has_pool từ False → True
villa_no_pool.add_pool()

# In trạng thái SAU khi cải tạo — Pool phải đổi thành "Yes"
print("AFTER:")
villa_no_pool.display_listing()
