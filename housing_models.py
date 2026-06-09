class Property:

    def __init__(self, prop_id, address, price_bil_vnd, sqm):
        # Validate: prop_id, price_bil_vnd, and sqm must all be positive numbers
        if (isinstance(prop_id, (int, float)) and prop_id > 0 and
                isinstance(price_bil_vnd, (int, float)) and price_bil_vnd > 0 and
                isinstance(sqm, (int, float)) and sqm > 0):

            self.prop_id = prop_id
            self.address = address
            self.price_bil_vnd = price_bil_vnd
            self.sqm = sqm

            print(
                f"--- System: [ID: {self.prop_id}] at [{self.address}] successfully constructed ---")

        else:
            print(
                f"--- Error: Invalid data for ID [{prop_id}] at [{address}]. Values must be positive. ---")

    def display_metrics(self):
        """Calculate and print the price per square meter."""
        price_per_sqm = self.price_bil_vnd / self.sqm
        print(
            f"ID: {self.prop_id} | Listing: {self.address} | Price: {price_per_sqm:.4f} Billion VND / sqm")

    def is_affordable(self, budget):
        """Return True if property price is within budget, False otherwise."""
        return self.price_bil_vnd <= budget

    def update_price(self, new_price):
        """Update the property price and confirm the change."""
        self.price_bil_vnd = new_price
        print(
            f"--- System: ID [{self.prop_id}] price updated to {self.price_bil_vnd:.2f}B VND ---")

    def is_larger_than(self, other):
        """Return True if this property's sqm is greater than the other property's sqm."""
        return self.sqm > other.sqm


# ── Test ─────────────────────────────────────────────────────────────────────

# Mock Data A — should succeed
prop_a = Property(101, "12A Cau Giay St", 4.5, 65)

# Mock Data B — should fail (price and sqm are not positive)
prop_b = Property(102, "Unknown Alley", -1.0, 0)

# Step 2 — Call both methods on prop_a with a budget of 5.0B
print()
prop_a.display_metrics()
print(f"Is affordable (budget 5.0B)? {prop_a.is_affordable(5.0)}")

# ── Step 3 — Iterative Analysis ───────────────────────────────────────────────

mock_database = [
    Property(103, "88 Tay Ho Rd",    12.0, 120),
    Property(104, "5 Nguyen Trai",    3.2,  50),
    Property(101, "12A Cau Giay St",  4.5,  65),
]

print()
print("=== Portfolio Metrics ===")
for prop in mock_database:
    prop.display_metrics()

# ── Step 4 — Dynamic State Modification ──────────────────────────────────────

print()
print("=== Applying 10% Price Increase ===")
for prop in mock_database:
    prop.update_price(prop.price_bil_vnd * 1.10)

print()
print("=== Verification: ID 103 after update ===")
mock_database[0].display_metrics()

# ── Step 5 — Comparative Logic (Object-to-Object) ────────────────────────────

tay_ho = mock_database[0]   # ID 103, 120 sqm
nguyen_trai = mock_database[1]   # ID 104,  50 sqm

result = tay_ho.is_larger_than(nguyen_trai)
print(
    f"\nIs ID {tay_ho.prop_id} larger than ID {nguyen_trai.prop_id}? {result}")

# 1. What class/type is this object?
print(type(mock_database[0]))

# 2. All capabilities of the object
print(dir(mock_database[0]))

# 3. How Python stores the data internally
print(mock_database[0].__dict__)
